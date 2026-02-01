"""
Storage Proxy Plugin for file system
"""

from storage_proxy import StorageRoot, StorageProxy, StorageProxyFactory


class StorageRootFilesystem(StorageRoot):
    def __init__(self):
        super().__init__()


class StorageProxyFilesystem(StorageProxy):
    def __init__(self):
        super().__init__()


class StorageProxyFactoryFilesystem(StorageProxyFactory):
    def __init__(self):
        super().__init__()
