import fs from "fs"
import path from "path"
import { fileURLToPath, pathToFileURL } from "url"

const __filename = fileURLToPath(import.meta.url)
const __dirname = path.dirname(__filename)

const PRODUCTS_DIR = path.resolve(__dirname, "../src/data/products")
const DETAILS_DIR = path.resolve(__dirname, "../src/data/productDetails")
const IMAGES_DIR = path.resolve(__dirname, "../public/img/products")

const IMAGE_EXT = [".png", ".jpg", ".jpeg", ".webp"]
const MAX_IMAGES = 10

// --------------------
// 1. ПАПКА DETAILS
// --------------------
if (!fs.existsSync(DETAILS_DIR)) {
  fs.mkdirSync(DETAILS_DIR, { recursive: true })
}

const files = fs.readdirSync(PRODUCTS_DIR).filter(f => f.endsWith(".js"))

console.log(`🔍 Найдено файлов с товарами: ${files.length}`)

const indexImports = []
const indexSpread = []

// --------------------
// 2. ГЕНЕРАЦИЯ DETAILS
// --------------------
for (const file of files) {
  const filePath = path.join(PRODUCTS_DIR, file)
  const module = await import(pathToFileURL(filePath))

  const exportKey = Object.keys(module).find(k => k.endsWith("Products"))
  if (!exportKey) continue

  const products = module[exportKey]
  if (!Array.isArray(products) || !products.length) continue

  const category = products[0].category
  const detailsVar = `${category}Details`
  const details = {}

  for (const product of products) {
    const productImageDir = path.join(
      IMAGES_DIR,
      product.category,
      product.slug
    )

    let images = []

    if (fs.existsSync(productImageDir)) {
      images = fs
        .readdirSync(productImageDir)
        .filter(f =>
          IMAGE_EXT.includes(path.extname(f).toLowerCase())
        )
        .slice(0, MAX_IMAGES)
        .map(f =>
          `/img/products/${product.category}/${product.slug}/${f}`
        )
    }

    // fallback если картинок нет
    if (images.length === 0 && product.image) {
      images = [product.image]
    }

    details[product.slug] = {
      images,
      description: {
        ru: `${product.title} — подробное описание товара.`,
        en: `${product.title} detailed description.`,
        uz: `${product.title} — batafsil tavsif.`,
      },
      specs: {
        ru: {
          Категория: product.category,
          Бренд: product.brand,
        },
      },
    }
  }

  const outFile = path.join(DETAILS_DIR, `${category}.js`)
  fs.writeFileSync(
    outFile,
    `export const ${detailsVar} = ${JSON.stringify(details, null, 2)}`,
    "utf-8"
  )

  indexImports.push(`import { ${detailsVar} } from "./${category}"`)
  indexSpread.push(`  ...${detailsVar},`)

  console.log(`✅ ${detailsVar} → создан (${products.length} товаров)`)
}

// --------------------
// 3. index.js
// --------------------
fs.writeFileSync(
  path.join(DETAILS_DIR, "index.js"),
  `
${indexImports.join("\n")}

export const productDetails = {
${indexSpread.join("\n")}
}
`.trim(),
  "utf-8"
)

console.log("📦 index.js → обновлён")
console.log("🚀 Генерация завершена")
