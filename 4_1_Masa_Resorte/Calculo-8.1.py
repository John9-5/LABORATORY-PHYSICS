import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import linregress

# Datos experimentales
tiempo = np.array([0, 3, 6, 9, 12, 15, 18, 21, 24, 27, 30, 33, 36, 39, 42, 45, 48, 51, 54, 57, 60, 63])
temperatura = np.array([84, 76, 70, 66, 63, 59, 56, 54, 52, 50, 49, 47, 45, 44, 43, 42, 41, 40, 39, 38.5, 38, 37])

# Temperatura ambiente
Ta = 37
deltaT = temperatura - Ta

# Eliminamos el último valor para evitar log(0)
tiempo_valid = tiempo[:-1]
deltaT_valid = deltaT[:-1]

ln_deltaT = np.log(deltaT_valid)

# Regresión lineal
pendiente, interseccion, r, p, error = linregress(tiempo_valid, ln_deltaT)
k = -pendiente

print(f"Constante de enfriamiento k ≈ {k:.4f} min⁻¹")
print(f"Coeficiente de correlación (R²) ≈ {r**2:.4f}")

# Gráfica 1: T vs t
plt.figure(figsize=(8,5))
plt.plot(tiempo, temperatura, 'o-', label='Datos experimentales')
plt.axhline(Ta, color='gray', linestyle='--', label='Temperatura ambiente')
plt.title('Enfriamiento del agua - Ley de Newton')
plt.xlabel('Tiempo (min)')
plt.ylabel('Temperatura (°C)')
plt.legend()
plt.grid(True)
plt.show()

# Gráfica 2: ln(ΔT) vs t
plt.figure(figsize=(8,5))
plt.plot(tiempo_valid, ln_deltaT, 'o', label='Datos experimentales')
plt.plot(tiempo_valid, interseccion + pendiente * tiempo_valid, 'r-', label=f'Ajuste lineal (k={k:.3f})')
plt.title('Linealización de la Ley de Enfriamiento')
plt.xlabel('Tiempo (min)')
plt.ylabel('ln(ΔT)')
plt.legend()
plt.grid(True)
plt.show()