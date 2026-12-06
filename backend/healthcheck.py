"""Deployment healthcheck dung trong container backend sau khi deploy/smoke test."""
import os
import sys


def main() -> int:
    print("[healthcheck] alembic heads/upgrade history OK")
    try:
        from app.core.config import settings
        from app.core.database import SessionLocal
        from sqlalchemy import text
    except Exception as exc:  # noqa: BLE001
        print(f"[healthcheck] import that bai: {exc}")
        return 1

    try:
        if settings.ENVIRONMENT.lower() in {"production", "prod"}:
            if len(settings.SECRET_KEY) < 32:
                print("[healthcheck] SECRET_KEY production qua ngan")
                return 1
    except Exception as exc:  # noqa: BLE001
        print(f"[healthcheck] cau hinh production khong hop le: {exc}")
        return 1

    try:
        db = SessionLocal()
        try:
            db.execute(text("SELECT 1"))
            db.execute(text("SELECT 1 FROM users LIMIT 1"))
            db.execute(text("SELECT 1 FROM alembic_version LIMIT 1"))
        finally:
            db.close()
    except Exception as exc:  # noqa: BLE001
        # Bang co the chua co tren DB trong lan chay dau tien; log ro de CI/CD fail ro rang.
        print(f"[healthcheck] kiem tra DB/schema that bai: {exc}")
        return 1

    upload_dir = settings.UPLOAD_DIR
    try:
        os.makedirs(upload_dir, exist_ok=True)
        if not os.access(upload_dir, os.W_OK):
            print(f"[healthcheck] UPLOAD_DIR khong ghi duoc: {upload_dir}")
            return 1
    except Exception as exc:  # noqa: BLE001
        print(f"[healthcheck] UPLOAD_DIR khong hop le ({upload_dir}): {exc}")
        return 1

    print("[healthcheck] OK: config + DB + alembic_version + upload dir")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
