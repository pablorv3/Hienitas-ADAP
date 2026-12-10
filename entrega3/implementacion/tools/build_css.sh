#!/bin/sh
# Regenera static/css/tailwind.css (solo necesario si se cambian clases en la interfaz). Requiere Node: npm i tailwindcss@3
cd "$(dirname "$0")" && npx tailwindcss@3 -c tailwind.config.js -i input.css -o ../static/css/tailwind.css --minify
