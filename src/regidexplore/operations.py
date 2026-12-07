import os
import stat
import shutil
from regidexplore.constants import AVOID_FOLDER

def resolve_path(cwd: str, target: str) -> str:
    return os.path.abspath(os.path.join(cwd, os.path.expanduser(target)))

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
    
def make_folder(path: str, folders: list[str]) -> tuple[list[str], list[tuple[str, str]]]:
    created: list[str] = []
    failed: list[tuple[str, str]] = []

    for name in folders:
        target = resolve_path(path, name)

        try:
            os.mkdir(target)
            created.append(target)
        except OSError as e:
            failed.append((target, e.strerror or str(e)))

    return created, failed
    

def create_file(path: str, content: str = "") -> None:
    with open(path, "x", encoding="utf-8") as f:
        f.write(content)

def rename(path: str, new_name: str) -> str:
    if not os.path.lexists(path):
        raise FileNotFoundError(f"Path not found: {path}")
    if new_name in ("",".","..") or os.sep in new_name or (os.altsep and os.altsep in new_name):
        raise ValueError(f"Invalid new name (use mv to move): {new_name}")

    target = os.path.join(os.path.dirname(path), new_name)
    print(target)
    print(path)

    if os.path.lexists(target):
        raise FileExistsError(f"Already exists: {target}")

    os.rename(path, target)
    return target


def copy_path(src: str, dst: str) -> str:
    if not os.path.lexists(src):
        raise FileNotFoundError(f"Path not found: {src}")

    target = os.path.join(dst, os.path.basename(src)) if os.path.isdir(dst) else dst

    if os.path.lexists(target):
        raise FileExistsError(f"Already exits: {target}")

    if os.path.isdir(src):
        src_real = os.path.realpath(src)
        target_real = os.path.realpath(target)

        if os.path.commonpath([src_real, target_real]) == src_real:
            raise ValueError(f"Cannot copy a folder into itself: {target}")

        shutil.copytree(src, target, symlinks=True)
    else:
        shutil.copy2(src, target)

    return target

def move_path(src: str, dst: str) -> str:
    if not os.path.lexists(src):
        raise FileNotFoundError(f"Path not found: {src}")

    if os.path.isfile(dst):
        raise ValueError(F"Cannot move path to a file: {dst}")

    if not os.path.exists(os.path.dirname(dst)):
        raise FileNotFoundError(f"Path not found: {os.path.dirname(dst)}")

    src_real = os.path.realpath(src)
    target_real = os.path.realpath(dst)

    if os.path.commonpath([src_real, target_real]) == src_real:
        raise ValueError(f"Cannot copy a folder into itself: {dst}")
    
    target = shutil.move(src, dst)

    return target

def remove(path: str) -> str:
    if not os.path.exists(path):
        raise FileNotFoundError(f"Path not found: {path}")

    if os.path.isdir(path):
        confirm = input(f"Are you sure to delete this folder and file inside {path} (y or n) ?: ")

        if str(confirm).lower() == "y":
            shutil.rmtree(path)
            return f"Folder and file inside it removed: {path}"
        
    elif os.path.isfile(path):
        confirm = input(f"Are you sure to delete this file {path} (y or n) ?: ")
        
        if str(confirm).lower() == "y":
            os.remove(path)
            return f"File removed: {path}"

def search_file(root: str, keyword: str) -> list[str]:
    result = []

    for root, dirs, files in os.walk(root):

        dirs[:] = [
            d for d in dirs
            if d not in AVOID_FOLDER and not d.startswith(".")
        ]

        for name in files:
            if keyword.lower() in name.lower() and os.path.isfile(resolve_path(root, name)):
                result.append(resolve_path(root, name))

    return result

def folder_tree(path: str, max_depth = 3):
    pass

def read_file(path: str, max_bytes = 4096) -> tuple[str,bool]:
    if max_bytes <= 0:
        raise ValueError(f"max_bytes must be greater than zero")
    if not os.path.exists(path):
        raise FileNotFoundError(f"Path not found: {path}")
    if os.path.isdir(path):
        raise IsADirectoryError(f"Path is a directory, not a file: {path}")
    if not os.path.isfile(path):
        raise OSError(f"Not a reguler file: {path}")
    if not os.access(path, os.R_OK):
        raise PermissionError(f"Permission denied: {path}")
    
    with open(path, "rb") as f:
        file_content = f.read(max_bytes + 1)

    truncated = len(file_content) > max_bytes
    file_content = file_content[:max_bytes]

    if b"\x00" in file_content:
        raise ValueError(f"Binary file, cannot preview: {path}")

    return file_content.decode("utf-8", errors="replace"), truncated
