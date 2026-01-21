from PIL import Image
import numpy as np

img1 = Image.open("image1.png").convert("L")
a1 = np.array(img1, dtype=np.uint8)

img2 = Image.open("image2.png").convert("L")
a2 = np.array(img2, dtype=np.uint8)

output = np.zeros(a1.shape, dtype=np.uint8)

for i in range(a1.shape[0]):
    for j in range(a1.shape[1]):
        if a1[i, j] != a2[i, j]:
            output[i, j] = 255
        else:
            output[i, j] = 0

output_img = Image.fromarray(output)
output_img.save("output.png")