import os
from datetime import datetime

def list_dir(path: str, show_hidden: bool = False) -> list[os.DirEntry]:
    result = []


    for item in os.listdir(path):
        item_path = os.path.join(path, item)
        if item[0] == "." and not show_hidden:
            continue
        
        if os.path.isfile(item_path):
            file_size = os.path.getsize(item_path)
            last_edited = datetime.fromtimestamp(os.path.getmtime(item_path))
            
            result.append(f"{item} | File | {file_size} | {last_edited}")

        elif os.path.isdir(item_path):
            path_size = os.path.getsize(item_path)
            last_edited = datetime.fromtimestamp(os.path.getmtime(item_path))
            result.append(f"{item} | Directory | {path_size} | {last_edited}")

    return result 

def change_dir(current: str, target: str) -> None:
    pass

def file_info(path: str) -> None:
    pass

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
