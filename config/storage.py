import os

from django.conf import settings
from storages.backends.s3boto3 import S3Boto3Storage
from django.core.files.storage import FileSystemStorage


# Warehouse 1: your computer
class LocalMediaStorage(FileSystemStorage):
    """
    Uses MEDIA_ROOT / MEDIA_URL
    """
    pass


# Warehouse 2: Amazon S3
class S3MediaStorage(S3Boto3Storage):
    location = ""
    file_overwrite = False
    default_acl = None


# The menu: word -> warehouse
BACKENDS = {
    "local": LocalMediaStorage,
    "s3": S3MediaStorage,
}


# The manager: reads .env and picks a warehouse
def get_media_storage():
    backend = os.getenv("MEDIA_STORAGE", "local").lower()
    storage_class = BACKENDS.get(backend, LocalMediaStorage)
    return storage_class()