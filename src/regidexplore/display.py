from rich.console import Console
from rich.markup import escape
from rich.table import Table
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
    console.print(f"{f"{PREFIX}: " if prefix else ''} - {text}")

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
    table_info = Table(title = f"Information of {data['name']}")
    table_info.add_column("Attribute", justify="left", style="cyan")
    table_info.add_column("Value", justify="left", style="green")

    data["parent_dir"] = data["parent_dir"].split("/")[-1]
    data["size"] = format_bytes(int(data["size"] if data["size"] != None else 0))
    data["last_edited"] = format_time(int(data["last_edited"]))
    data["last_access"] = format_time(int(data["last_access"]))
    data["created_time"] = format_time(int(data["created_time"]))

    for key,value in data.items():
        table_info.add_row(str(key), str(value))
    
    console.print()    
    console.print(table_info)
    console.print()