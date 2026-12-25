# 92 - QR Codes

This lesson uses the `qrcode` package to create a QR code image from text entered in the terminal.

## Setup

Install the dependency using the Python interpreter selected in VS Code. From the repository root, run:

```powershell
python -m pip install -r .\92-qr-codes\requirements.txt
```

The `pil` extra installs Pillow, which the example uses to create a PNG image. If `python` refers to a different interpreter, use the selected interpreter's executable instead.

## `main.py`: generating an image

- The program asks for a URL and removes leading and trailing whitespace with `strip()`.
- `QRCode()` creates a QR code, `add_data()` adds the input, and `make_image()` creates the image.
- `Path(__file__).resolve().parent` locates this lesson's folder, so `save()` writes `qrcode.png` next to `main.py` regardless of the current working directory. Running the program again overwrites that file.
- A confirmation message appears after the image is saved. The example does not validate the entered URL.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to run it. Enter a URL in the integrated terminal, then look for `qrcode.png` in this lesson's folder.

## Further reading

- [qrcode on PyPI](https://pypi.org/project/qrcode/)
- [Pillow documentation](https://pillow.readthedocs.io/en/stable/)