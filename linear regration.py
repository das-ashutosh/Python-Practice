import numpy as np
import matplotlib.pyplot as plt

# Dataset
x = np.array([13, 16, 19, 21, 24, 26, 29, 31, 34, 37])
y = np.array([5.4, 6.2, 7.0, 7.5, 8.1, 8.7, 9.2, 9.6, 10.3, 11.0])

n = len(x)

# Calculate regression coefficients
Sxx = np.sum(x**2) - (np.sum(x)**2 / n)
Sxy = np.sum(x*y) - (np.sum(x)*np.sum(y) / n)

b = Sxy / Sxx
a = np.mean(y) - b * np.mean(x)

# Predicted valuesb
y_pred = a + b*x

# Residuals
e = y - y_pred

# Standard error of estimate
Se = np.sqrt(np.sum(e**2) / (n-2))

# Generate regression line
x_line = np.linspace(min(x)-2, max(x)+2, 200)
y_line = a + b*x_line

# Plot
plt.figure(figsize=(10, 7))

plt.scatter(x, y, color='black', s=60, label='Observed Data')

plt.plot(x_line, y_line, linewidth=2,
         label='Regression Line')

# Standard error boundaries
plt.plot(x_line, y_line + Se, '--',
         label='Upper Boundary (+Se)')

plt.plot(x_line, y_line - Se, '--',
         label='Lower Boundary (-Se)')

# Regression equation
plt.text(
    0.35, 0.55,
    f'Y = {a:.3f} + {b:.3f}X',
    transform=plt.gca().transAxes,
    fontsize=13
)

# Labels
plt.xlabel('X')
plt.ylabel('Y')
plt.title('Linear Regression with Standard Error')

plt.legend()
plt.grid(False)
plt.tight_layout()

plt.show()

print("Regression Equation:")
print(f"Y = {a:.4f} + {b:.4f}X")

print("Standard Error of Estimate:", round(Se, 4))
