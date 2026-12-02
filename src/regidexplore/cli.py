from importlib.metadata import metadata
import typer
from regidexplore.explorer import start_explorer
from regidexplore.display import defaultcp, infocp

# get metadata for current program details in toml file
package_metadata = metadata("regidexplore")

# app is a decorator from typer library used for handling function, type hints and also as a decorator
app = typer.Typer(
    help="RegidExplore - Regionsid File Explorer CLI",
    add_completion=False,
    no_args_is_help=True
)

# run command used to start program at current directory 
@app.command()
def run(path: str = typer.Argument(".", help="Current Directory")):
    start_explorer(path)

# version command used to give an info about regidexplore development version
@app.command()
def version():
    infocp(f"regidexplore v{package_metadata['version']}")

# about command only detail about who behind regidexplore
@app.command()
def about():
    defaultcp("[bold cyan]RegidExplore[/bold cyan]\nRegionsid File Explorer CLI.\nCreated by [red]xnaizer.[/red]")

@app.command()
def help():
    defaultcp("Coming soon")


if __name__ == "__main__":
    app()