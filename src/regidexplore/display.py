from importlib.metadata import metadata
import os
from regidexplore.constants import constants_help
from rich.console import Console
from rich.markup import escape
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from regidexplore.utils import format_bytes, format_time

console = Console()
PREFIX = escape("[REGX]")

# used as a default and custom input rich text value
def defaultcp(text: str) -> None:
    console.print(f"\n{PREFIX}: {text}\n")

# print text with green output indicate the output is success
def correctcp(text: str) -> None:
    console.print(f"\n{PREFIX}: [green]{text}[/green]\n")

# print text with blue output as an information output
def infocp(text: str) -> None:
    console.print(f"\n{PREFIX}: [cyan]{text}[/cyan]\n")

# print text with yellow output indicate warning
def cautioncp(text: str) -> None:
    console.print(f"\n{PREFIX}: [yellow]{text}[/yellow]\n")

# print text with red output indicate something went wrong
def errorcp(error: Exception | str) -> None:
    console.print(f"\n{PREFIX}: [red]{error}[/red]\n")

# used for multiple output without spacing 
def nospacecp(text: str, prefix: bool = False) -> None:
    console.print(f"{f"{PREFIX}: " if prefix else ''}{text}")

def list_dir_to_table(entries: list[dict], title: str = "") -> None:
    table = Table(title=title)

    table.add_column("Name", justify="left", style="bold red")
    table.add_column("Type", justify="left", style="cyan")
    table.add_column("Size", justify="right", style="green")
    table.add_column("Last Modified", justify="center", style="yellow")
    
    for entry in entries:
        size = "-" if entry["size"] is None else format_bytes(entry["size"])
        modified = "-" if entry["mtime"] is None else format_time(entry["mtime"])
        table.add_row(escape(entry["name"]), entry["type"], size, modified)

    console.print("\n")
    console.print(table)
    console.print("\n")

def clear_console():
    console.clear()

def info_to_list(data: dict) -> None:

    def valuate(value, formatter = str) -> str:
        return "-" if value is None else escape(formatter(value))

    rows = [
        ("Name", valuate(data["name"])),
        ("Type", valuate(data["type"])),
        ("Path", valuate(data["path"])),
        ("Extension", valuate(data["extension"])),
        ("Size", valuate(data["size"], format_bytes)),
        ("Permissions", valuate(data["permissions"])),
        ("Readable", "Yes" if data["can_read"] else "No"),
        ("Writable", "Yes" if data["can_write"] else "No"),
        ("Modified", valuate(data["modified"], format_time)),
        ("Accessed", valuate(data["accessed"], format_time)),
        ("Created", valuate(data["created"], format_time)),
    ]

    table = Table(title = f"Information of {escape(data['name'])}")
    table.add_column("Attribute", justify="left", style="cyan")
    table.add_column("Value", justify="left", style="green")

    for key,value in rows:
        table.add_row(key, value)
    
    console.print()    
    console.print(table)
    console.print()

def read_to_print(content: str, file_name: str,  truncated: bool = False) -> None:
    console.print()
    console.print(Panel(
        Text(content),
        title=escape(file_name),
        subtitle="truncated" if truncated else None,
    ))
    console.print()


def help(target: str | None = None) -> None:
    console.print()
    console.print("Regionsid CLI Explorer by [red]Xnaizer[/red]")
    console.print(f"Current Version v{metadata('regidexplore')['version']}")

    table = Table(title="List Of Commands Help")

    match target:
        case "list_dir":
            console.print(Panel(
                Text("""
List all files and directories in the current working directory.

Usage:
  list_dir       -> List all visible items
  list_dir -a    -> Include hidden items
                """),
                title="List Directory Information"
            ))
            console.print()

        case "change_dir":
            console.print(Panel(
                Text("""
Change the current working directory.

Usage:
  change_dir <path>

Example:
  change_dir ../documents
                """),
                title="Change Directory Information"
            ))
            console.print()

        case "file_info":
            console.print(Panel(
                Text("""
Display detailed information about a file or directory.

Usage:
  file_info <path>

Information:
  Name, type, extension, size, permissions, access status, and timestamps.
                """),
                title="File Information"
            ))
            console.print()

        case "make_folder":
            console.print(Panel(
                Text("""
Create one or multiple directories.

Usage:
  make_folder <folder_name> [folder_name ...]

Example:
  make_folder documents images projects
                """),
                title="Make Folder Information"
            ))
            console.print()

        case "create_file":
            console.print(Panel(
                Text("""
Create a new file with optional content.

Usage:
  create_file <path>

Example:
  create_file notes.txt
                """),
                title="Create File Information"
            ))
            console.print()

        case "rename":
            console.print(Panel(
                Text("""
Rename an existing file or directory.

Usage:
  rename <path> <new_name>

Note:
  Only renames within the same parent directory.
                """),
                title="Rename Information"
            ))
            console.print()

        case "copy_path":
            console.print(Panel(
                Text("""
Copy a file or directory to another location.

Usage:
  copy_path <source> <destination>

Note:
  Supports files and directories.
                """),
                title="Copy Path Information"
            ))
            console.print()

        case "move_path":
            console.print(Panel(
                Text("""
Move a file or directory to another location.

Usage:
  move_path <source> <destination>
                """),
                title="Move Path Information"
            ))
            console.print()

        case "remove":
            console.print(Panel(
                Text("""
Delete a file or directory.

Usage:
  rm <folder or file>
                """),
                title="Delete Path Information"
            ))
            console.print()

        case "search_file":
            console.print(Panel(
                Text("""
Search a file with given keyword in important folder only.

Usage:
  search <keyword>

                """),
                title="Search Keyword in Files Information"
            ))
            console.print()

        case "folder_tree":
            pass

        case "read_file":
            console.print(Panel(
                Text("""
Preview the contents of a text file.

Usage:
  read_file <path>

Note:
  Supports limited-size previews to avoid loading large files.
                """),
                title="Read File Information"
            ))
            console.print()

        case _:
            table.add_column("Available Functions", justify="left", style="cyan")
            table.add_column("Commands", justify="center", style="green bold")
            table.add_column("About", justify="left", style="yellow")

            table.add_row(
                "Help Information",
                "help <command>",
                "Display detailed help for a specific command."
            )

            for cmd in constants_help:
                table.add_row(cmd['function'], cmd['command'], cmd['summary'])

            console.print()
            console.print(table)
            console.print()


def cli_help():
    console.print()
    console.print(Panel(
        Text("""
    RegIDExplore is a command-line file explorer for managing and inspecting files and directories.
    
    Available Commands:
    
      run [path]     Start the file explorer at the specified directory.
      version        Display the current application version.
      about          Display information about RegIDExplore.
      help           Display available commands and usage information.
    
    Examples:
    
      regidexplore run
      regidexplore run ~/Documents
      regidexplore version
      regidexplore about
      regidexplore help
        """),
        title="RegIDExplore Help",
        border_style="cyan"
    ))
    console.print()     

def less_basename(text: str, base_name: str) -> str:
    index_basename = int(text.find(base_name))
    return text[index_basename:]

def search_cp(datas: list[str], root: str, keyword: str) -> None:
    base_name = os.path.basename(root)
    alter_value = []

    for data in datas:
        alter_value.append(less_basename(data, base_name))

    console.print()    
    console.print(Panel(
        Text("\n".join(alter_value)),
        title=escape(f"Searching '{keyword}' in {less_basename(root, base_name)}"),
    ))
    console.print()