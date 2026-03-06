import fs from "fs"
import path from "path"
import { fileURLToPath } from "url"

/**
 * Определяем абсолютный путь к текущему файлу
 */
const __filename = fileURLToPath(import.meta.url)
const __dirname = path.dirname(__filename)

/**
 * Путь к frontend/src (предполагаем структуру:
 * project-root/
 *   └── frontend/
 *        └── src/
 *   └── scripts/
 */
const ROOT_DIR = path.resolve(__dirname, "../src")

const FILE_EXTENSIONS = [".vue", ".js", ".ts"]

function replaceInFile(filePath) {
  const content = fs.readFileSync(filePath, "utf8")

  if (!content.includes("₽")) return

  const updated = content.replace(/₽/g, "сум")

  fs.writeFileSync(filePath, updated, "utf8")
  console.log("✔ Updated:", filePath)
}

function walkDir(dir) {
  if (!fs.existsSync(dir)) {
    console.error("❌ Directory not found:", dir)
    process.exit(1)
  }

  fs.readdirSync(dir).forEach(file => {
    const fullPath = path.join(dir, file)
    const stat = fs.statSync(fullPath)

    if (stat.isDirectory()) {
      walkDir(fullPath)
    } else {
      const ext = path.extname(fullPath)
      if (FILE_EXTENSIONS.includes(ext)) {
        replaceInFile(fullPath)
      }
    }
  })
}

console.log("🔍 Scanning directory:", ROOT_DIR)

walkDir(ROOT_DIR)

console.log("✅ Done replacing ₽ → сум")
