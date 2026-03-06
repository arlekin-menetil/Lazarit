import fs from "fs"
import path from "path"
import { fileURLToPath, pathToFileURL } from "url"

const __filename = fileURLToPath(import.meta.url)
const __dirname = path.dirname(__filename)

const PRODUCTS_DIR = path.resolve(__dirname, "../src/data/products")
const IMAGES_DIR = path.resolve(__dirname, "../public/img/products")

// --------------------
// 1. ЧИТАЕМ ФАЙЛЫ ТОВАРОВ
// --------------------
const files = fs
  .readdirSync(PRODUCTS_DIR)
  .filter(f => f.endsWith(".js"))

console.log(`🔍 Найдено файлов с товарами: ${files.length}`)

let created = 0

for (const file of files) {
  const filePath = path.join(PRODUCTS_DIR, file)
  const module = await import(pathToFileURL(filePath))

  const exportKey = Object.keys(module).find(k => k.endsWith("Products"))
  if (!exportKey) continue

  const products = module[exportKey]
  if (!Array.isArray(products)) continue

  for (const product of products) {
    const productDir = path.join(
      IMAGES_DIR,
      product.category,
      product.slug
    )

    if (!fs.existsSync(productDir)) {
      fs.mkdirSync(productDir, { recursive: true })

      // чтобы Git видел папку
      fs.writeFileSync(
        path.join(productDir, ".gitkeep"),
        ""
      )

      created++
      console.log(`📁 Создано: ${product.category}/${product.slug}`)
    }
  }
}

console.log(`✅ Готово. Создано папок: ${created}`)
