# epub-manager

In-place ePub manger



# dev

* pyproject.toml
    * https://packaging.python.org/en/latest/guides/writing-pyproject-toml/

* `StorageProxyFactory` Proxy factory, this manages walkihg the user through connected to a Storage Server (local file
  system with desire permissions, google drive for an account ...)
* `StorageProxy` this represents the connections to the Storage server (file system w/permissions, google drive for a
  user), new 'StorageRoot' are created through a standard interface (assuming file hierarchy type structure)
* `StorageRoot` this represents a root location on a `StorageProxy` that logically contains the actual epub files, and  


## tried and not used
### rclone ?
rclone was trying to pull down all the files into a cache, not what we want
* https://ubuntuhandbook.org/index.php/2024/05/set-up-google-drive-ubuntu-2404/
    * `sudo apt install rclone`
    * `rclone rcd --rc-web-gui`
