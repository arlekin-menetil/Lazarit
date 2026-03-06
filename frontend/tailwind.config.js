/** @type {import('tailwindcss').Config} */
export default {
  darkMode: "class", // 🔥 ОБЯЗАТЕЛЬНО

  content: [
    "./index.html",
    "./src/**/*.{vue,js,ts}",
  ],

  theme: {
    extend: {
      colors: {
        "tech-bg": "#0A0F1C",
        "tech-card": "#121826",
        "tech-primary": "#1E90FF",
        "tech-primary2": "#2563EB",
        "tech-border": "#1F2937",
        "tech-light": "#E5E7EB",
        "tech-muted": "#94A3B8",
      },
    },
  },

  plugins: [],
}
