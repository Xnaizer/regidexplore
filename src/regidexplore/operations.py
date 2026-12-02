import os

def list_dir(path: str, show_hidden=False) -> list[os.DirEntry]:
    pass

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
