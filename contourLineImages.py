import numpy as np
import matplotlib.pyplot as plt

# ==============================
# TERRAIN PARAMETERS
# ==============================
size = 3000     # grid resolution (number of points in X and Y)
scale = 5.0     # grid range, from -scale to +scale
levels = 18     # number of contour lines

# ==============================
# IMAGE PARAMETERS
# ==============================
width_cm = 80   # width in centimeters
height_cm = 80  # height in centimeters
dpi = 300       # print resolution in dots per inch

# Convert cm to inches (matplotlib uses inches in figsize)
width_in = width_cm / 2.54
height_in = height_cm / 2.54

# ==============================
# CREATE THE GRID OF POINTS
# ==============================
x = np.linspace(-scale, scale, size)
y = np.linspace(-scale, scale, size)
X, Y = np.meshgrid(x, y)

# ==============================
# PROCEDURAL RANDOM FUNCTION
# ==============================
freq1 = np.random.uniform(0.8, 2.0)   # frequency for X axis
freq2 = np.random.uniform(0.4, 2.0)   # frequency for Y axis
phase = np.random.uniform(0, np.pi)   # random phase shift

Z = (np.sin(freq1 * X + phase) +
     np.cos(freq2 * Y - phase) +
     np.sin(X * Y * 0.5))

# ==============================
# NORMALIZE VALUES
# ==============================
Z = (Z - Z.min()) / (Z.max() - Z.min())

# ==============================
# PLOT
# ==============================
plt.figure(figsize=(width_in, height_in), facecolor="black")

plt.contour(X, Y, Z,
            levels=levels,
            colors="white",
            linewidths=1.5)

plt.axis("off")                        # remove axes and ticks
plt.gca().set_aspect("equal")          # keep square proportions
plt.gca().set_facecolor("black")       # black background
plt.tight_layout()                     # adjust margins

# ==============================
# SAVE IMAGES
# ==============================
# Save as PNG (raster)
plt.savefig("topography.png",
            dpi=dpi,
            facecolor="black",
            bbox_inches="tight")

# Save as SVG (vector)
plt.savefig("topography.svg",
            format="svg",          # specify SVG format
            facecolor="black",
            bbox_inches="tight")

# Show on screen
plt.show()
