from pathlib import Path

def start_explorer(path: str = ".") -> None:
    target = Path(path).resolve()
    print(f"Explorer dimulai di: {target}")