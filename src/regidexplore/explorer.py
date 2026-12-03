import os
from regidexplore.display import defaultcp, correctcp, errorcp, infocp, clear_console, list_dir_to_table, info_to_list
from regidexplore.operations import list_dir, change_dir, file_info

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

                case "ls" | "dir":
                    show_hidden = "-a" in args
                    list_dir_to_table(list_dir(cwd, show_hidden), "List Of Directory")

                case "cd":
                    target = " ".join(args) if args else "~"
                    cwd = change_dir(cwd, target)

                case "info":
                    reference_path = os.path.abspath(os.path.join(cwd, os.path.expanduser(" ".join(args))))
                    info_to_list(file_info(reference_path))

                
                case "pwd":
                    defaultcp("coming soon")
                case "clear" | "cls":
                    clear_console()
                case "exit" | "quit" | "x":
                    errorcp("NOOooo WhY wHYY dOnT lEaVE mEEee..")
                    break
                case _:
                    infocp(f"Unknown command: {command}")

        except OSError as e:
            errorcp(str(e))
        