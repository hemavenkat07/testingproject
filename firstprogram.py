import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import numpy as np

# Define the function
def f(x, y):
    return np.sin(x) + np.cos(y) + 0.2 * x * y

# Create the data for the surface plot
x = np.linspace(-5, 5, 50)
y = np.linspace(-5, 5, 50)
X, Y = np.meshgrid(x, y)
Z = f(X, Y)

# Choose a point to visualize the partial derivatives
x0 = 2
y0 = -3
z0 = f(x0, y0)

# Calculate partial derivatives (approximately for visualization)
h = 0.001
df_dx = (f(x0 + h, y0) - f(x0, y0)) / h
df_dy = (f(x0, y0 + h) - f(x0, y0)) / h

# Create points for the tangent lines
dx = np.linspace(x0 - 1, x0 + 1, 10)
dy = np.linspace(y0 - 1, y0 + 1, 10)
Zx_tangent = z0 + df_dx * (dx - x0)
Zy_tangent = z0 + df_dy * (dy - y0)

# Create the figure and axes
fig = plt.figure(figsize=(12, 10))
ax = fig.add_subplot(111, projection='3d')

# Plot the surface
ax.plot_surface(X, Y, Z, cmap='viridis', alpha=0.7)

# Plot the point
ax.scatter(x0, y0, z0, color='red', s=50, label=f'Point ({x0:.2f}, {y0:.2f}, {z0:.2f})')

# Plot the tangent line in the x-direction (at y=y0)
ax.plot(dx, np.full_like(dx, y0), Zx_tangent, color='blue', linewidth=2, label=f'Tangent in x ($\partial f / \partial x \approx {df_dx:.2f}$)')

# Plot the tangent line in the y-direction (at x=x0)
ax.plot(np.full_like(dy, x0), dy, Zy_tangent, color='green', linewidth=2, label=f'Tangent in y ($\partial f / \partial y \approx {df_dy:.2f}$)')

# Set labels and title
ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_zlabel('z')
ax.set_title('3D Surface with Tangent Lines Illustrating Partial Derivatives')
ax.legend()

# Show the plot
plt.show()