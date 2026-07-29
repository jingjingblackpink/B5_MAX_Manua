import os
from pyzbar.pyzbar import decode
from PIL import Image

QR_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "爱津二维码_首页.png")

if not os.path.exists(QR_FILE):
    print(f"错误: 找不到二维码文件 {QR_FILE}")
    exit(1)

img = Image.open(QR_FILE)
results = decode(img)

if not results:
    print("错误: 未能解码二维码")
    exit(1)

for r in results:
    url = r.data.decode("utf-8")
    print(f"解码成功!")
    print(f"类型: {r.type}")
    print(f"内容: {url}")
    print(f"校验: {'通过 ✓' if url == 'https://jingjingblackpink.github.io/B5_MAX_Manual/' else '不匹配 ✗'}")
