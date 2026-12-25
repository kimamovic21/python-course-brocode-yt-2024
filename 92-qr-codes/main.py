from pathlib import Path

import qrcode

url = input("Enter the URL: ").strip()
file_path = Path(__file__).resolve().parent / "qrcode.png"

qr = qrcode.QRCode()
qr.add_data(url)

img = qr.make_image()
img.save(file_path)

print("QR Code was generated!")
