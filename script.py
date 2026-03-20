import numpy as np
import matplotlib.pyplot as plt
import csv

# Sistema de ecuaciones
A = np.array([[2, 1], [1, -1]])
B = np.array([5, 1])

sol = np.linalg.solve(A, B)

print("Solución:", sol)

# Graficar
x = np.linspace(-10, 10, 100)
y1 = 5 - 2 * x
y2 = x - 1

plt.figure()
plt.plot(x, y1, label="2x + y = 5")
plt.plot(x, y2, label="x - y = 1")
plt.scatter(sol[0], sol[1])

plt.legend()
plt.title("Sistema de ecuaciones")
plt.savefig("soluciones.png")
plt.close()

# Guardar CSV
with open("resultados.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["x", "y"])
    writer.writerow(sol.tolist())