import numpy as np
import matplotlib.pyplot as plt

n = np.arange(5)
x = np.array([1, 2, 3, 4, 5])


def desplazar(senal, k):
    """Devuelve senal[n - k] rellenando con ceros (sin rotación circular)."""
    y = np.zeros_like(senal)
    if k > 0:
        y[k:] = senal[:-k]
    elif k < 0:
        y[:k] = senal[-k:]
    else:
        y[:] = senal
    return y


sistemas = {
    "A: y[n] = 6x[n]\n(Lineal, Invariante, Causal)":       6 * x,
    "B: y[n] = x[n] + x[n-1]\n(Lineal, Con memoria)":      x + desplazar(x, 1),  # x[n-1], con x[-1] = 0
    "C: y[n] = x²[n]\n(No lineal)":                         x**2,
    "D: y[n] = x[n+2]\n(No causal)":                        desplazar(x, -2),  # x[n+2], muestras futuras fuera de rango = 0
    "E: y[n] = n²·x[n]\n(Variante en el tiempo)":           n**2 * x,
    "F: y[n] = x[n] + 5\n(No lineal por offset)":           x + 5,
}

fig, axes = plt.subplots(2, 3, figsize=(14, 7))
axes = axes.flatten()

for ax, (titulo, y) in zip(axes, sistemas.items()):
    ax.stem(n, y, basefmt=" ")
    ax.set_title(titulo, fontsize=10)
    ax.set_xlabel("n")
    ax.set_ylabel("Amplitud")
    ax.grid(True, alpha=0.4)

plt.suptitle("Clasificación de Sistemas Discretos", fontsize=13, fontweight='bold')
plt.tight_layout()
plt.show()