import time
import board
import busio
from PIL import Image, ImageDraw, ImageFont
import adafruit_ssd1306
import psutil
import os
import socket

i2c = busio.I2C(board.SCL, board.SDA)
oled = adafruit_ssd1306.SSD1306_I2C(128, 64, i2c)




oled.fill(0)
oled.show()

font = ImageFont.load_default()
def get_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80)) 
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "N/A"

def show_status():
    try:
        temp = os.popen("vcgencmd measure_temp").readline().replace("temp=", "").strip()
    except:
        temp = "N/A"

    cpu_usage = psutil.cpu_percent(interval=0.5) #how often 
    ip = get_ip()

    image = Image.new("1", (oled.width, oled.height))
    draw = ImageDraw.Draw(image)

    draw.text((0, 0), f"CPU Temp: {temp}", font=font, fill=255)
    draw.text((0, 20), f"CPU Usage: {cpu_usage}%", font=font, fill=255)
    draw.text((0, 40), f"IP: {ip}", font=font, fill=255)

    image = image.rotate(180)


    oled.image(image)
    oled.show()



try:
    while True:
        show_status()
        time.sleep(1)

except KeyboardInterrupt:
    oled.fill(0)
    oled.show()
