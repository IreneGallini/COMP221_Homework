import imageTools as imageTools
import math

# Load the original picture
pic = imageTools.Picture("alba.jpeg")
width = pic.getWidth()
height = pic.getHeight()

# ---------------------------------------------------------
# Step 1: Gaussian Blur (5x5 kernel for noise reduction)
# ---------------------------------------------------------
blurredImg = imageTools.Picture(width, height)

gaussian_kernel = [
    [1/273,  4/273,  7/273,  4/273, 1/273],
    [4/273, 16/273, 26/273, 16/273, 4/273],
    [7/273, 26/273, 41/273, 26/273, 7/273],
    [4/273, 16/273, 26/273, 16/273, 4/273],
    [1/273,  4/273,  7/273,  4/273, 1/273]
]

for y in range(2, height - 2):
    for x in range(2, width - 2):
        sumRed, sumGreen, sumBlue = 0.0, 0.0, 0.0
        for ky in range(-2, 3):
            for kx in range(-2, 3):
                r, g, b = pic.getColor(x + kx, y + ky)
                w = gaussian_kernel[ky + 2][kx + 2]
                sumRed += r * w
                sumGreen += g * w
                sumBlue += b * w
        
        # Convert to grayscale during blur
        gray = int(0.299 * sumRed + 0.587 * sumGreen + 0.114 * sumBlue)
        blurredImg.setColor(x, y, (gray, gray, gray))

# ---------------------------------------------------------
# Step 2: Sobel Gradients (Magnitude and Angle)
# ---------------------------------------------------------
x_kernel = [[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]]
y_kernel = [[ 1, 2, 1], [ 0, 0, 0], [-1,-2,-1]]

magnitude = [[0.0 for _ in range(width)] for _ in range(height)]
angle = [[0.0 for _ in range(width)] for _ in range(height)]

for y in range(2, height - 2):
    for x in range(2, width - 2):
        Gx, Gy = 0.0, 0.0
        for ky in range(-1, 2):
            for kx in range(-1, 2):
                gray, _, _ = blurredImg.getColor(x + kx, y + ky)
                Gx += gray * x_kernel[ky + 1][kx + 1]
                Gy += gray * y_kernel[ky + 1][kx + 1]
        
        mag = math.sqrt(Gx**2 + Gy**2)
        magnitude[y][x] = mag
        
        # Angle in degrees (0 to 180)
        theta = math.degrees(math.atan2(Gy, Gx))
        if theta < 0:
            theta += 180
        angle[y][x] = theta

# ---------------------------------------------------------
# Step 3: Non-Maximum Suppression (Thinning edges)
# ---------------------------------------------------------
nms = [[0.0 for _ in range(width)] for _ in range(height)]

for y in range(2, height - 2):
    for x in range(2, width - 2):
        ang = angle[y][x]
        mag = magnitude[y][x]
        
        # Determine neighbor pixels along the gradient direction
        if (0 <= ang < 22.5) or (157.5 <= ang <= 180):
            q = magnitude[y][x + 1]
            r = magnitude[y][x - 1]
        elif 22.5 <= ang < 67.5:
            q = magnitude[y + 1][x - 1]
            r = magnitude[y - 1][x + 1]
        elif 67.5 <= ang < 112.5:
            q = magnitude[y + 1][x]
            r = magnitude[y - 1][x]
        elif 112.5 <= ang < 157.5:
            q = magnitude[y - 1][x - 1]
            r = magnitude[y + 1][x + 1]

        if mag >= q and mag >= r:
            nms[y][x] = mag
        else:
            nms[y][x] = 0.0

# ---------------------------------------------------------
# Step 4 & 5: Double Thresholding and Hysteresis
# ---------------------------------------------------------
low_threshold = 20.0
high_threshold = 50.0

canny_map = [[0 for _ in range(width)] for _ in range(height)]

# Strong edges = 255, Weak edges = 75, Non-edges = 0
for y in range(2, height - 2):
    for x in range(2, width - 2):
        val = nms[y][x]
        if val >= high_threshold:
            canny_map[y][x] = 255
        elif val >= low_threshold:
            canny_map[y][x] = 75
        else:
            canny_map[y][x] = 0

# Edge tracking by hysteresis: keep weak edges if connected to strong edges
edgeImg = imageTools.Picture(width, height)

for y in range(2, height - 2):
    for x in range(2, width - 2):
        if canny_map[y][x] == 255:
            edgeImg.setColor(x, y, (255, 255, 255))
        elif canny_map[y][x] == 75:
            # Check 8-connected neighbors for any strong edge
            has_strong_neighbor = False
            for ny in range(-1, 2):
                for nx in range(-1, 2):
                    if canny_map[y + ny][x + nx] == 255:
                        has_strong_neighbor = True
                        break
                if has_strong_neighbor:
                    break
            
            if has_strong_neighbor:
                edgeImg.setColor(x, y, (255, 255, 255))
            else:
                edgeImg.setColor(x, y, (0, 0, 0))
        else:
            edgeImg.setColor(x, y, (0, 0, 0))

# Save output Canny image
edgeImg.save("cannyEdgeName.jpg")
print("Canny edge detection complete! Image saved as cannyEdgeName.jpg")