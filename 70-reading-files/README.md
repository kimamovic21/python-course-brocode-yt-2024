# 70 - Reading Files

This lesson reads the text, JSON, and CSV files created by [lesson 69](../69-writing-files/). It builds the source directory from the location of `main.py`, so it does not depend on the terminal's current working directory.

## `main.py`: reading three file formats

- `source_dir` points to the sibling `69-writing-files` folder, and each `file_path` selects one of its generated output files.
- The text example opens `output.txt` as UTF-8 and reads the whole file.
- The JSON example opens `output.json` and uses `json.load()` to convert its contents into Python data.
- The CSV example opens `output.csv` with `newline=""` and passes the file to `csv.reader()`. The loop prints each row as a list of values.
- Each read handles a missing file and a permission error with a clear message. If the files are missing, run the `main.py` example in lesson 69 first to create them.

## Run the example

First run `69-writing-files/main.py` to generate the files. Then open this lesson's `main.py` in VS Code and press **Ctrl+S** to run it. The contents of all three files appear in the integrated terminal.

## Further reading

- [Python documentation: `pathlib`](https://docs.python.org/3/library/pathlib.html)
- [Python documentation: `json`](https://docs.python.org/3/library/json.html)
- [Python documentation: `csv`](https://docs.python.org/3/library/csv.html)