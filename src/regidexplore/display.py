from rich.console import Console
from rich.markup import escape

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
def nospacecp(text: str) -> None:
    console.print(f"{PREFIX}: {text}")

def clear_console():
    console.clear()