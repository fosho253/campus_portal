from PIL import Image, ImageDraw

img = Image.new("RGB", (160, 160), "#214d68")
d = ImageDraw.Draw(img)
d.ellipse((10, 10, 150, 150), fill="#ffdb70")
d.ellipse((30, 30, 130, 130), fill="#214d68")
d.rectangle((72, 55, 88, 105), fill="#ffdb70")   # simple "I" mark
d.rectangle((55, 55, 105, 67), fill="#ffdb70")
img.save("portal/static/portal/images/logo.png")
print("logo.png created")