# RegidExplore

**RegidExplore** is a command-line (CLI) file explorer written in Python. It lets you browse folders, change directories, read files, create / copy / move / delete files and folders, and search for files, all from a single interactive terminal session with a clean, colorful output (tables and panels).

Created by **xnaizer** for Regionsid.

## Requirements

- Python **3.13** or newer
- [uv](https://docs.astral.sh/uv/) (recommended)

Dependencies (`typer` and `rich`) are installed automatically.

## Installation

```bash
git clone <this-repo-url>
cd regidexplore

# install dependencies
uv sync
```

Optionally, install it as a global command:

```bash
uv tool install .
```

## Usage

Start the explorer in your current folder:

```bash
uv run regidexplore run
```

Or open it in a specific folder:

```bash
uv run regidexplore run ~/Documents
```

> If you installed it globally (`uv tool install .`), just run `regidexplore run`.

Once inside, you will see a prompt like this:

```
[REGX]: /home/user/Documents ->
```

Type a command at the prompt and press Enter. To leave, type `exit`.

## CLI Commands (outside the explorer)

| Command | Description |
| --- | --- |
| `regidexplore run [path]` | Start the explorer at `path` (default: current folder) |
| `regidexplore version` | Show the app version |
| `regidexplore about` | Show information about RegidExplore |
| `regidexplore help` | Show the list of CLI commands |

## Explorer Commands (inside the explorer)

After running `regidexplore run`, the following commands are available at the `[REGX]` prompt.

| Command | Aliases | Description | Example |
| --- | --- | --- | --- |
| `ls` | `dir` | List the current folder. Add `-a` to include hidden files | `ls` / `ls -a` |
| `cd <path>` | | Change folder. With no argument, goes to home (`~`) | `cd ../projects` |
| `info [path]` | | Show details of a file/folder: type, size, permissions, created/modified/accessed time. With no argument, uses the current folder | `info notes.txt` |
| `read <file> [max_bytes]` | | Preview a text file (default 4096 bytes; binary files cannot be previewed) | `read app.log 1000` |
| `mkdir <name> [name2 ...]` | `makefolder`, `createdict` | Create one or more folders at once | `mkdir docs images` |
| `touch <file> [content]` | `createfile` | Create a new file (optionally with initial content). Fails if the file already exists | `touch notes.txt hello world` |
| `rename <path> <new_name>` | | Rename a file/folder (only within the same folder) | `rename old.txt new.txt` |
| `cp <source> <destination>` | `copy` | Copy a file or folder | `cp a.txt backup/` |
| `mv <source> <destination>` | `move` | Move a file or folder | `mv a.txt archive/` |
| `rm <path>` | `remove` | Delete a file/folder. Asks for `y` / `n` confirmation first | `rm old.txt` |
| `search <keyword>` | `sr` | Search for files by name from the current folder downward | `search report` |
| `help` | | Show the command help list | `help` |
| `clear` | `cls` | Clear the screen | `clear` |
| `exit` | `quit`, `x` | Leave the explorer | `exit` |

### Notes

- Paths can be relative (`../folder`) or use `~` for your home folder.
- Names containing spaces must be wrapped in quotes, e.g. `cd "My Documents"`.
- `rm` on a folder deletes **everything inside it**, so read the confirmation carefully.
- `search` skips common heavy or irrelevant folders such as `.git`, `node_modules`, `venv`, `__pycache__`, `dist`, `build`, and hidden folders.

## Project Structure

```
src/regidexplore/
├── cli.py          # command entry point (run, version, about, help)
├── explorer.py     # interactive loop and command routing
├── operations.py   # file operation logic (list, copy, move, remove, search, etc.)
├── display.py      # output rendering (tables, panels, colors) with rich
├── constants.py    # help text and ignored folder list
└── utils.py        # file size and time formatting
```

## Built With

- [Typer](https://typer.tiangolo.com/) for the CLI commands
- [Rich](https://rich.readthedocs.io/) for terminal output

## License
This project is licensed under the MIT License.