import os
import stat

def resolve_path(cwd: str, target: str) -> str:
    os.path.abspath(os.path.join(cwd, os.path.expanduser(target)))

def list_dir(path: str, show_hidden: bool = False) -> list[os.DirEntry]:
    entries = []

    with os.scandir(path) as data:
        for item in data:
            if not show_hidden and item.name.startswith("."):
                continue

            try:
                item_stats = item.stat(follow_symlinks=False)
            except OSError:
                entries.append({
                    "name": item.name,
                    "type": "Unknown",
                    "size": None, 
                    "mtime": None
                })
                continue

            if item.is_symlink():
                kind = "Symlink"
            elif item.is_dir():
                kind = "Directory"
            else:
                kind = "File"

            entries.append({
                "name": item.name,
                "type": kind,
                "size": item_stats.st_size,
                "mtime": item_stats.st_mtime,
            })

    # listdir is slower than scandir so we alter it.

    # for item in os.listdir(path):
    #     item_path = os.path.join(path, item)
    #     if item[0] == "." and not show_hidden:
    #         continue
        
    #     if os.path.isfile(item_path):
    #         file_size = os.path.getsize(item_path)
    #         last_edited = datetime.fromtimestamp(os.path.getmtime(item_path))
            
    #         entries.append(f"{item} | File | {file_size} | {last_edited}")

    #     elif os.path.isdir(item_path):
    #         path_size = os.path.getsize(item_path)
    #         last_edited = datetime.fromtimestamp(os.path.getmtime(item_path))
    #         entries.append(f"{item} | Directory | {path_size} | {last_edited}")

    return entries 

def change_dir(current: str, target: str) -> str:
    new_path = resolve_path(current, target)

    if not os.path.exists(new_path):
        raise FileNotFoundError(f"Path not found: {new_path}")
    if not os.path.isdir(new_path):
        raise NotADirectoryError(f"Not a directory: {new_path}")
    if not os.access(new_path, os.R_OK | os.X_OK):
        raise PermissionError(f"Permission denied: {new_path}")
    
    return new_path

def file_info(path: str) -> dict:
    if not os.path.lexists(path):
        raise FileNotFoundError(f"Path not found: {path}")

    stats_info = os.lstat(path)
    file_name = os.path.basename(path)
    extension = os.path.splitext(file_name)[1]

    if stat.S_ISLNK(stats_info.st_mode):
        kind = "Symlink"
    elif stat.S_ISDIR(stats_info.st_mode):
        kind = "Directory"
    else:
        kind = "File"

    return {
        "name": file_name,
        "type": kind,
        "path": path,
        "extension": extension or None,
        "size": None if kind == "Directory" else stats_info.st_size,
        "permissions": stat.filemode(stats_info.st_mode),
        "can_read": os.access(path, os.R_OK),
        "can_write": os.access(path, os.W_OK),
        "modified": stats_info.st_mtime,
        "accessed": stats_info.st_atime,
        "created": getattr(stats_info, "st_birthtime", None),
    }
    
def make_folder(path: str) -> None:
    pass

def create_file(path: str) -> None:
    pass

def rename(path: str, new_name: str) -> None:
    pass

def copy_path(src: str, dst: str) -> None:
    pass

def move_path(src: str, dst: str) -> None:
    pass

def remove(path: str) -> None:
    pass

def search_file(root: str, keyword: str) -> list[str]:
    pass

def folder_tree(path: str, max_depth = 3):
    pass

def read_file(path: str, max_bytes = 4096) -> str:
    pass
