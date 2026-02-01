"""
Storage Poxy Plugin for Google Drive
"""

from storage_proxy import StorageRoot, StorageProxy, StorageProxyFactory


class StorageRootGoogleDrive(StorageRoot):
    def __init__(self):
        super().__init__()


class StorageProxyGoogleDrive(StorageProxy):
    def __init__(self):
        super().__init__()


class StorageProxyFactoryGoogleDrive(StorageProxyFactory):
    def __init__(self):
        super().__init__()
