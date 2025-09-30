import matplotlib.pyplot as plt
import numpy as np

x = np.array([2023, 2024, 2025, 2026])
y1 = np.array([15, 25, 30, 20])
y2 = np.array([17, 23, 38, 5])
y3 = np.array([13, 15, 20, 30])

# Create a dictionary with all the keyword arguments.
# Then when you plot a line, you can unpack the dictionary
line_style = dict(marker=".",
                  markersize=15,
                  markerfacecolor="#d042ff",
                  markeredgecolor="#d042ff",
                  linestyle="solid",
                  linewidth=4)



# Markers can be ".", "o", "v", "*", and more...
# markersize can be abbreviated to ms
# markerfacecolor can be abbreviated to mfc
# markeredgecolor can be abbreviated to mec
plt.plot(x, y1, color="#0033ff", **line_style)

plt.plot(x, y2, color="#33ff00",  **line_style)

plt.plot(x, y3, color="#ff0000",  **line_style)

plt.show()