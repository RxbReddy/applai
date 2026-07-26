from abc import ABC, abstractmethod


class AbstractStorageProvider(ABC):
    """Abstract interface for storage (Local Filesystem, S3, GCS, etc.)"""

    @abstractmethod
    async def save_file(self, file_path: str, content: bytes) -> str:
        """Saves file bytes and returns the stored URI/path."""
        pass

    @abstractmethod
    async def read_file(self, file_path: str) -> bytes:
        """Reads file bytes from storage."""
        pass

    @abstractmethod
    async def delete_file(self, file_path: str) -> bool:
        """Deletes file from storage."""
        pass
