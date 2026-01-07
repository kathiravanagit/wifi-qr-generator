# Wi-Fi QR Generator

Simple script to generate a Wi‑Fi QR code image from SSID and password using `wifi_qr.py`.

## Requirements

- Python 3.8+
- pip
- Packages: `wifi-qrcode-generator`, `Pillow`

## Install

Install dependencies in your environment:

```bash
pip install wifi-qrcode-generator Pillow
```

## Usage

Edit `wifi_qr.py` to set your network `ssid`, `password`, and `security` type (e.g., `WPA`, `WPA2`, `WEP`, or `nopass`). Then run:

```bash
python wifi_qr.py
```

This will create `wifi_qr.png` in the same folder and open it using the default image viewer.

## Example (`wifi_qr.py`)

```python
from wifi_qrcode_generator import wifi_qrcode as Wifi_qrcode
from PIL import Image

ssid = "YourNetwork"
password = "YourPassword"
security = "WPA"

qr = Wifi_qrcode(ssid, False, security, password)
qr.make_image().save("wifi_qr.png")

Image.open("wifi_qr.png").show()
```

## Notes

- Keep this script and the generated image private if your network is sensitive.
- For headless environments, remove the `Image.open(...).show()` line and use the saved file.
