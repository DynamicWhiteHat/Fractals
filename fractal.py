import numpy as np
import matplotlib.pyplot as plt
from PIL import Image, ImageFilter


def mandelbrot(c, max_iterations):
    z = 0
    for n in range(max_iterations):
        if abs(z) > 2:
            return n
        z = z*z + c
    return max_iterations

def mandelbrotSet(xmin, xmax, ymin, ymax, width, height, max_iterations):
    x = np.linspace(xmin, xmax, width)
    y = np.linspace(ymin, ymax, height)
    mset = np.zeros((height, width))

    for i in range(height):
        for j in  range (width):
           c = complex(x[j], y[i])
           mset[i, j] = mandelbrot(c, max_iterations)

    return mset

# Coordinates to Seahorse Valley
xmin = -0.75364388703
xmax = -0.73364388703
ymin =  0.12182590421
ymax =  0.14182590421

width, height = 1000, 1000
max_iterations = 500

mandelbrotImage = mandelbrotSet(xmin, xmax, ymin, ymax, width, height, max_iterations)

mandelbrot_uint8 = (mandelbrotImage / mandelbrotImage.max() * 255).astype(np.uint8)
img = Image.fromarray(mandelbrot_uint8)
sharpened_img = img.filter(ImageFilter.SHARPEN)

plt.imshow(sharpened_img, cmap='hot')
plt.title('Mandelbrot Set: Seahorse Valley')
plt.axis('off')
plt.show()

