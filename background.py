from PIL import Image

original_img = Image.open("Figure_2Sharp.png")
width, height = original_img.size
print(f"Image size: {width}x{height}")
cropped = original_img.crop((143,58,369+143,369+58))
cropped.save("croppedSharp.png")
