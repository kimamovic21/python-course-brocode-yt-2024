# 69 - Writing Files

This lesson writes text, JSON, and CSV data to files inside the `69-writing-files` folder. The output directory is derived from the location of `main.py`, so the files are created beside the script even when it is run from the repository root or another working directory.

## `main.py`: creating three file formats

- `Path(__file__).resolve().parent` identifies the directory containing this script. Each output path is built from that directory and a filename.
- The text example writes a short string to `output.txt`.
- The JSON example serializes the `employee` dictionary to `output.json` with indentation for readability.
- The CSV example writes the header and employee rows to `output.csv`. Opening the file with `newline=""` is the recommended pattern for the `csv` module.
- Each file is opened in `"w"` mode, so a later run replaces that output file's contents. The files are saved in this lesson folder, not the repository root.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. The three output files are created in this folder, and success messages appear in the integrated terminal.

## Further reading

- [Python documentation: `pathlib`](https://docs.python.org/3/library/pathlib.html)
- [Python documentation: `json`](https://docs.python.org/3/library/json.html)
- [Python documentation: `csv`](https://docs.python.org/3/library/csv.html)