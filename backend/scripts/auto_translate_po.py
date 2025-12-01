#!/usr/bin/env python3
"""
Auto-translate .po files under locale/*/LC_MESSAGES/*.po

Usage:
  python scripts/auto_translate_po.py --source=ru --targets=en,uz --backend=openai

Environment:
  - For deepl backend: set DEEPL_API_KEY
  - For openai backend: set OPENAI_API_KEY
"""

import os
import argparse
import polib
import time
from pathlib import Path
from typing import List

# --- backend adapters ---
def translate_google(texts: List[str], src: str, tgt: str):
    # googletrans (pip install googletrans==4.0.0-rc1)
    from googletrans import Translator
    t = Translator()
    results = t.translate(texts, src=src, dest=tgt)
    return [r.text for r in results]

def translate_deepl(texts: List[str], src: str, tgt: str):
    # pip install requests
    import requests, os
    key = os.environ.get("DEEPL_API_KEY")
    if not key:
        raise RuntimeError("DEEPL_API_KEY not found in env")
    url = "https://api-free.deepl.com/v2/translate"
    out = []
    for chunk_start in range(0, len(texts), 10):
        chunk = texts[chunk_start:chunk_start+10]
        data = [("auth_key", key), ("source_lang", src.upper()), ("target_lang", tgt.upper())]
        for t in chunk:
            data.append(("text", t))
        r = requests.post(url, data=data)
        r.raise_for_status()
        j = r.json()
        out.extend([item["text"] for item in j["translations"]])
        time.sleep(0.5)
    return out

def translate_openai(texts: List[str], src: str, tgt: str):
    # pip install openai
    import os, openai
    key = os.environ.get("OPENAI_API_KEY")
    if not key:
        raise RuntimeError("OPENAI_API_KEY not found in env")
    openai.api_key = key
    out = []
    for t in texts:
        prompt = f"Translate the following text from {src} to {tgt} preserving placeholders like %(id)s or {{name}} and keeping short context:\n\n{t}\n\nTranslation:"
        resp = openai.ChatCompletion.create(
            model="gpt-4o-mini", # adapt to available model; or use "gpt-4o-mini" / "gpt-4o" etc.
            messages=[{"role":"user","content":prompt}],
            max_tokens=400,
            temperature=0.0,
        )
        translated = resp["choices"][0]["message"]["content"].strip()
        out.append(translated)
        time.sleep(0.3)
    return out

# map
BACKENDS = {
    "google": translate_google,
    "deepl": translate_deepl,
    "openai": translate_openai,
}

# --- main po-processing ---
def process_po_file(path: Path, src_lang: str, tgt_lang: str, backend_fn, dry_run=False, batch_size=30):
    po = polib.pofile(str(path))
    # Collect entries needing translation
    entries = []
    for entry in po:
        if entry.msgid and (not entry.msgstr or entry.msgstr.strip() == "") and not entry.obsolete:
            # skip multiline or HTML? keep for translation
            entries.append(entry)
    if not entries:
        print(f"[skip] {path} — nothing to translate")
        return 0

    texts = [e.msgid for e in entries]
    translated_texts = []
    # batch
    for i in range(0, len(texts), batch_size):
        chunk = texts[i:i+batch_size]
        print(f"Translating {len(chunk)} strings ({i+1}-{i+len(chunk)}) for {path.name} -> {tgt_lang}")
        translated_chunk = backend_fn(chunk, src_lang, tgt_lang)
        translated_texts.extend(translated_chunk)

    # assign translations back (try to preserve placeholders)
    for entry, tr in zip(entries, translated_texts):
        entry.msgstr = tr

    if not dry_run:
        po.save()
        print(f"[saved] {path}")
    else:
        print(f"[dry] would save {path}")

    return len(entries)

def find_po_files(locale_root: str, src_lang: str, tgt_lang: str):
    out = []
    # look under locale/<src_lang>/LC_MESSAGES/*.po and map to target file
    src_dir = Path(locale_root) / src_lang / "LC_MESSAGES"
    tgt_dir = Path(locale_root) / tgt_lang / "LC_MESSAGES"
    if not src_dir.exists():
        print(f"[warn] source dir not found: {src_dir}")
        return out
    if not tgt_dir.exists():
        print(f"[info] creating target dir: {tgt_dir}")
        tgt_dir.mkdir(parents=True, exist_ok=True)
    for src_file in src_dir.glob("*.po"):
        tgt_file = tgt_dir / src_file.name
        # if target .po doesn't exist, copy source as template (msgstr empty) to target
        if not tgt_file.exists():
            tpl = polib.pofile(str(src_file))
            for e in tpl:
                e.msgstr = ""
            tpl.save(str(tgt_file))
            print(f"[created template] {tgt_file}")
        out.append((src_file, tgt_file))
    return out

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--locale-root", default="locale")
    parser.add_argument("--source", default="ru", help="source language code (e.g. ru)")
    parser.add_argument("--targets", default="en,uz", help="comma separated target langs")
    parser.add_argument("--backend", default="google", choices=list(BACKENDS.keys()))
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    locale_root = args.locale_root
    src = args.source
    targets = [t.strip() for t in args.targets.split(",") if t.strip()]
    backend = args.backend
    backend_fn = BACKENDS[backend]

    total = 0
    for tgt in targets:
        print(f"\n=== Translating {src} -> {tgt} using {backend} ===")
        pairs = find_po_files(locale_root, src, tgt)
        for src_file, tgt_file in pairs:
            # we always translate from src_file.msgid into tgt_file.msgstr
            # load target PO (we created it if missing)
            # To keep simple: we'll translate msgid -> msgstr
            # Use process_po_file on tgt_file (but msgid from src)
            # We'll copy msgids from src into tgt when empty
            src_po = polib.pofile(str(src_file))
            tgt_po = polib.pofile(str(tgt_file))
            # ensure tgt_po has same msgids
            if len(tgt_po) != len(src_po):
                # rebuild target po with same msgids
                new_po = polib.POFile()
                for e in src_po:
                    new_e = polib.POEntry(msgid=e.msgid, msgstr="")
                    new_po.append(new_e)
                new_po.save(str(tgt_file))
                tgt_po = new_po
            # temporarily write tgt_po path and process
            # We call translate on entries of tgt_po (which have msgid set)
            # create a small wrapper to pass texts
            def backend_wrapper(texts, s, t):
                return backend_fn(texts, s, t)
            n = process_po_file(tgt_file, src, tgt, backend_wrapper, dry_run=args.dry_run)
            total += n
    print(f"\nDone. Translated approx {total} strings.")

if __name__ == "__main__":
    main()
