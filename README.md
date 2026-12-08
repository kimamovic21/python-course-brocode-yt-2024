# Python Course - Bro Code

Learning materials for Python based on [Bro Code's Python Full Course on YouTube](https://www.youtube.com/watch?v=ix9cRaBkVe0). Each lesson lives in its own numbered folder with Python examples and a `README.md` that explains the concepts and provides further resources.

## Lessons

| Folder | Topic |
| --- | --- |
| [01-print](./01-print/) | Printing text with the `print()` function |
| [02-variables](./02-variables/) | Variables, data types, f-strings, and conditions |
| [03-type-casting](./03-type-casting/) | Converting values between data types |
| [04-user-input](./04-user-input/) | Reading and converting user input |
| [05-madlibs-game](./05-madlibs-game/) | Building a fill-in-the-blank story with user input |
| [06-if-statements](./06-if-statements/) | Making decisions with `if`, `elif`, and `else` |

New lessons will be added to numbered folders using the same structure.

## Running and development

Python 3 and VS Code with the Python and Run On Save extensions are required. Open the repository root folder in VS Code. Use **Python: Select Interpreter** from the Command Palette to choose your Python interpreter.

- To run a lesson automatically, open its `.py` file, make a change, and press **Ctrl+S**. Run On Save runs that file with the selected interpreter in the integrated terminal. If it uses `input()`, enter your answers in the terminal.
- To run a file without changing it, use the Python extension's **Run Python File** button in the editor, or open the integrated terminal at the repository root and run `python .\06-if-statements\main.py` (replace the path with the lesson file you want to run).
- Python files are formatted on save. To format a file manually, press **Shift+Alt+F**.
- Recommended VS Code extensions are listed in `.vscode/extensions.json`.

The first time you open the project, install the recommended extensions if VS Code prompts you to do so.

Python code in this project is **executed**, not compiled like programs in some other languages.

## AI assistants

Project-specific instructions are in [AGENTS.md](./AGENTS.md) (Codex), [CLAUDE.md](./CLAUDE.md) (Claude Code), and [.github/copilot-instructions.md](./.github/copilot-instructions.md) (GitHub Copilot).

## Reference

- [Bro Code - Python Full Course](https://www.youtube.com/watch?v=ix9cRaBkVe0)
- [PavanMudigonda/python-bro-code](https://github.com/PavanMudigonda/python-bro-code) — a reference for the topic sequence; examples in this repository are written independently.
- [Run On Save for VS Code](https://marketplace.visualstudio.com/items?itemName=pucelle.run-on-save)
- [Python documentation](https://docs.python.org/3/)
