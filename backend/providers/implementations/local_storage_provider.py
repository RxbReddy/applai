import os
import aiofiles
from backend.config.settings import settings
from backend.providers.base.storage_provider import AbstractStorageProvider


class LocalStorageProvider(AbstractStorageProvider):
    """Local filesystem storage implementation."""

    def __init__(self, base_dir: str | None = None):
        self.base_dir = base_dir or settings.STORAGE_DIR
        os.makedirs(self.base_dir, exist_ok=True)

    async def save_file(self, file_path: str, content: bytes) -> str:
        full_path = os.path.join(self.base_dir, file_path)
        os.makedirs(os.path.dirname(full_path), exist_ok=True)
        
        async with aiofiles.open(full_path, "wb") as f:
            await f.write(content)
            
        return full_path

    async def read_file(self, file_path: str) -> bytes:
        full_path = os.path.join(self.base_dir, file_path) if not os.isabs(file_path) else file_path
        async with aiofiles.open(full_path, "rb") as f:
            return await f.read()

    async def delete_file(self, file_path: str) -> bool:
        full_path = os.path.join(self.base_dir, file_path) if not os.isabs(file_path) else file_path
        if os.path.exists(full_path):
            os.remove(full_path)
            return True
        return False
