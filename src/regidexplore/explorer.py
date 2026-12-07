import os
import shlex
from rich.markup import escape
from regidexplore.display import defaultcp, correctcp, errorcp, infocp, clear_console, list_dir_to_table, info_to_list, read_to_print, cautioncp, help, search_cp
from regidexplore.operations import list_dir, change_dir, file_info, read_file, resolve_path, make_folder, create_file, rename, copy_path, move_path, remove, search_file

def start_explorer(path: str = ".") -> None:
    cwd = os.path.abspath(os.path.expanduser(path))

    while True:
        try: 
            line = input(f"[REGX]: {cwd} -> ").strip()
        except (EOFError, KeyboardInterrupt):
            break

        if not line:
            continue

        try:
            parts = shlex.split(line)
        except ValueError:
            cautioncp("Unbalanced quotes")
            continue
        
        command, *args = parts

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
                    target = args[0] if args else "."
                    info_to_list(file_info(resolve_path(cwd, target)))

                case "read":
                    if not args:
                        cautioncp("Usage: read <file> (max_bytes)")
                        continue
                    
                    path = resolve_path(cwd, args[0])
                    max_bytes = int(args[1]) if len(args) > 1 else 4096
                    content, truncated = read_file(path, max_bytes)
                    read_to_print(content, os.path.basename(path), truncated)

                case "makefolder" | "mkdir" | "createdict":
                    if not args:
                        cautioncp(f"Usage: mkdir | makefolder | createdict <folder_name> {escape('[name2 ...]')}")
                        continue
                    
                    created, failed = make_folder(cwd, args)

                    for path in created:
                        correctcp(f"Created: {escape(path)}")
                    for path, reason in failed:
                        errorcp(f"{escape(path)}: {escape(reason)}")

                case "touch" | "createfile":
                    if not args:
                        cautioncp(f"Usage touch <file> {escape('[content]')}")
                        continue

                    target = resolve_path(cwd, args[0])
                    content = " ".join(args[1:])
                    create_file(target, content)
                    correctcp(f"Created: {escape(target)}")
                
                case "rename":
                    if len(args) != 2:
                        cautioncp(f"Usage rename <target_path> {escape('[renamed_path]')}")
                        continue
                    
                    new_path = rename(resolve_path(cwd, args[0]), args[1])
                    correctcp(f"Renamed to: {escape(new_path)}")

                case "copy" | "cp":
                    if len(args) != 2:
                        cautioncp(f"Usage copy <source> <destination>")
                        continue

                    copied = copy_path(resolve_path(cwd, args[0]), resolve_path(cwd, args[1]))
                    correctcp(f"Copied to: {escape(copied)}")

                case "move" | "mv":
                    if len(args) != 2:
                        cautioncp(f"Usage move <source> <destination>")
                        continue

                    moved = move_path(resolve_path(cwd, args[0]), resolve_path(cwd, args[1]))
                    correctcp(f"Moved {escape(args[0])} to {escape(moved)}")

                case "rm" | "remove":
                    if not args:
                        cautioncp(f"Usage rm <folder or file>")
                        continue

                    target = " ".join(args)
                    result = remove(resolve_path(cwd, target))

                    cautioncp(f"Removing path cancelled: {target}") if result == None else correctcp(result)

                case "search" | "sr":
                    if not args:
                        cautioncp(f"Usage search <keyword>")
                        continue

                    keyword = " ".join(args)
                    search_cp(search_file(cwd, keyword), cwd, keyword)
                    
                case "help":
                    if args:
                        target = " ".join(args)
                        help(target)
                    else:
                        help(None)

                case "clear" | "cls":
                    clear_console()

                case "exit" | "quit" | "x":
                    errorcp("NOOooo WhY wHYY dOnT lEaVE mEEee..")
                    break
                
                case _:
                    infocp(f"Unknown command: {command}")

        except OSError as e:
            errorcp(str(e))
        