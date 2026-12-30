#!/bin/sh
# write to public/ for dev, dist/ for prod
if [ "$NODE_ENV" = "production" ]; then
    OUTPUT_DIR="/app/dist"
else
    OUTPUT_DIR="/app/public"
fi

mkdir -p "${OUTPUT_DIR}"
cat > "${OUTPUT_DIR}/config.js" << EOF
window.__CONFIG__ = {
  apiUrl: "${API_URL:-http://localhost/api/v1}",
}
EOF

exec "$@"
