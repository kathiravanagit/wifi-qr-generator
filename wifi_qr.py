from wifi_qrcode_generator import wifi_qrcode as Wifi_qrcode
from PIL import Image

ssid = "John Durairaj"
password = "JD7125"
security = "WPA"

qr = Wifi_qrcode(ssid, False, security, password)
qr.make_image().save("wifi_qr.png")

Image.open("wifi_qr.png").show()