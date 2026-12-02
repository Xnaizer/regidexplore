import os
from regidexplore.display import defaultcp, correctcp, errorcp, infocp, clear_console

def start_explorer(path: str = ".") -> None:
    cwd = os.path.abspath(os.path.expanduser(path))

    while True:
        try: 
            line = input(f"[REGX]: {cwd} -> ").strip()
        except (EOFError, KeyboardInterrupt):
            break

        if not line:
            continue

        command, *args = line.split()

        try:
            match command:
                case "hey":
                    correctcp("hewwo hewwo.. :D")
                case "ls":
                    defaultcp("coming soon")
                case "cd":
                    defaultcp("coming soon")
                case "pwd":
                    defaultcp("coming soon")
                case "clear" | "cls":
                    clear_console()
                case "exit":
                    errorcp("NOOooo WhY wHYY dOnT lEaVE mEEee..")
                    break
                case _:
                    infocp(f"Unknown command: {command}")
        except OSError as e:
            errorcp(str(e))
        