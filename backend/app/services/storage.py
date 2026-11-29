from pathlib import Path
from typing import BinaryIO
import boto3
from botocore.exceptions import BotoCoreError, ClientError
from app.core.config import get_settings
from app.core.logging import logger

settings = get_settings()


class StorageService:
    """Unified file storage supporting local filesystem (dev) and AWS S3 (prod)."""

    def __init__(self):
        self.backend = settings.STORAGE_BACKEND.lower()
        self.local_root = Path(settings.LOCAL_STORAGE_DIR).resolve()
        self.local_root.mkdir(parents=True, exist_ok=True)
        self._s3_client = None

    @property
    def s3_client(self):
        if self._s3_client is None:
            self._s3_client = boto3.client(
                "s3",
                aws_access_key_id=settings.AWS_ACCESS_KEY_ID or None,
                aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY or None,
                region_name=settings.AWS_REGION,
            )
        return self._s3_client

    def save_bytes(self, relative_key: str, data: bytes) -> str:
        safe_key = relative_key.lstrip("/").replace("\\", "/")
        if self.backend == "s3" and settings.AWS_S3_BUCKET:
            try:
                self.s3_client.put_object(
                    Bucket=settings.AWS_S3_BUCKET,
                    Key=safe_key,
                    Body=data,
                )
                return f"s3://{settings.AWS_S3_BUCKET}/{safe_key}"
            except (BotoCoreError, ClientError) as exc:
                logger.warning(f"S3 upload failed, falling back to local storage: {exc}")

        dest = self.local_root / safe_key
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
        return str(dest)

    def save_file(self, relative_key: str, file_obj: BinaryIO) -> str:
        data = file_obj.read()
        return self.save_bytes(relative_key, data)

    def read_bytes(self, stored_path: str) -> bytes:
        if stored_path.startswith("s3://"):
            _, rest = stored_path.split("s3://", 1)
            bucket, key = rest.split("/", 1)
            response = self.s3_client.get_object(Bucket=bucket, Key=key)
            return response["Body"].read()
        return Path(stored_path).read_bytes()

    def ensure_local_copy(self, stored_path: str, cache_name: str) -> str:
        if not stored_path.startswith("s3://"):
            return stored_path
        cache_path = self.local_root / "cache" / cache_name
        cache_path.parent.mkdir(parents=True, exist_ok=True)
        cache_path.write_bytes(self.read_bytes(stored_path))
        return str(cache_path)

    def delete_file(self, stored_path: str) -> None:
        if not stored_path:
            return
        if stored_path.startswith("s3://"):
            try:
                _, rest = stored_path.split("s3://", 1)
                bucket, key = rest.split("/", 1)
                self.s3_client.delete_object(Bucket=bucket, Key=key)
            except (BotoCoreError, ClientError) as exc:
                logger.warning(f"Failed deleting S3 object {stored_path}: {exc}")
            return

        path = Path(stored_path)
        if path.exists() and path.is_file():
            try:
                path.unlink()
            except OSError as exc:
                logger.warning(f"Failed deleting local file {stored_path}: {exc}")


storage_service = StorageService()
