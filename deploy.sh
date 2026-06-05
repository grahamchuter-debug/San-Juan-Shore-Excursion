#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"

if [[ ! -f node_modules/.bin/wrangler ]]; then
  npm install
fi

echo "Deploying San Juan Shore Excursion to Cloudflare..."
npx wrangler deploy

echo "Done. Check https://sanjuanshoreexcursion.com/ shortly."
