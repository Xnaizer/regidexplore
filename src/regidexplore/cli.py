from importlib.metadata import metadata
import typer
from rich.console import Console
from regidexplore.explorer import start_explorer

package_metadata = metadata("regidexplore")

console = Console()

app = typer.Typer(
    help="RegidExplore - Regionsid File Explorer CLI",
    add_completion=False,
    no_args_is_help=True
)

@app.command()
def run(path: str = typer.Argument(".", help="Current Directory")):
    start_explorer(path)

@app.command()
def version():
    console.print(f"regidexplore v{package_metadata['version']}")

@app.command()
def about():
    console.print("[bold]RegidExplore[/bold]\nRegionsid File Explorer CLI.\nCreated by xnaizer.")


if __name__ == "__main__":
    app()