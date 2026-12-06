#!/usr/bin/env bash
# Deploy mot image backend/frontend da build san: pull -> up -> migrate -> verify.
# Duoc dung chung cho VPS production va CI smoke test de tranh lenh lenh nhau.
set -euo pipefail

: "${BACKEND_IMAGE:?BACKEND_IMAGE is required (vd ghcr.io/.../backend:<sha>)}"
: "${FRONTEND_IMAGE:?FRONTEND_IMAGE is required (vd ghcr.io/.../frontend:<sha>)}"

HEALTH_URL="${BACKEND_HEALTH_URL:-http://localhost:${BACKEND_PORT:-8000}/health}"
TIMEOUT_SECONDS="${DEPLOY_TIMEOUT_SECONDS:-120}"

echo "[deploy] pull images..."
docker compose pull backend frontend

echo "[deploy] start db/redis + backend/frontend..."
docker compose up -d db redis backend frontend

echo "[deploy] doi backend khoi dong (toi da ${TIMEOUT_SECONDS}s)..."
deadline=$((SECONDS + TIMEOUT_SECONDS))
until docker compose exec -T backend python healthcheck.py >/tmp/deploy-healthcheck.log 2>&1; do
  if [ "$SECONDS" -ge "$deadline" ]; then
    echo "[deploy] backend chua ready sau ${TIMEOUT_SECONDS}s"
    cat /tmp/deploy-healthcheck.log || true
    docker compose ps -a
    docker compose logs --no-color --tail=100 backend || true
    exit 1
  fi
  sleep 5
done

echo "[deploy] healthcheck OK, chay lai migrate cho chac chan..."
docker compose exec -T backend alembic upgrade head

echo "[deploy] verify HTTP endpoint..."
curl --fail --silent --show-error "$HEALTH_URL"

echo "[deploy] verify frontend lang nghe OK..."
docker compose ps backend frontend

echo "[deploy] don image cu..."
docker image prune -f >/dev/null || true

echo "[deploy] DONE backend=${BACKEND_IMAGE} frontend=${FRONTEND_IMAGE}"
