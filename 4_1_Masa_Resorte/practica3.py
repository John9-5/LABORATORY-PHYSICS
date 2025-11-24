# ----------------------------------------------------------
# Cálculo del centro de masa y análisis por mínimos cuadrados
# ----------------------------------------------------------

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# 1. DATOS EXPERIMENTALES
# -----------------------------
x_cm = np.array([10,15,20,25,30,35,40,45,50,55,60,65,70,75,80,85])  # posición (cm)
F_N  = np.array([1.55, 1.6, 1.7, 1.75, 1.8, 1.95, 2.05, 2.1, 2.2, 2.3, 2.45, 2.5, 2.55, 2.6, 2.7, 2.75])  # fuerza (N)

# -----------------------------
# 2. CONVERSIONES Y CONSTANTES
# -----------------------------
x = x_cm / 100         # cm → m
L = 0.91               # longitud de la varilla (m)
m = 0.1475             # masa suspendida (kg)
m_v = 0.3027           # masa de la varilla (kg)
g = 9.81               # gravedad (m/s²)

# -----------------------------
# 3. CÁLCULOS PRINCIPALES
# -----------------------------
N = len(x)
sumx = np.sum(x)
sumF = np.sum(F_N)
sumx2 = np.sum(x**2)
sumxF = np.sum(x*F_N)

# Pendiente y ordenada (mínimos cuadrados)
m_exp = (N*sumxF - sumx*sumF) / (N*sumx2 - sumx**2)
b = (sumF - m_exp*sumx) / N

# Fuerza ajustada
F_fit = m_exp*x + b

# Residuos y desviación estándar
res = F_N - F_fit
s2 = np.sum(res**2) / (N - 2)
Sxx = np.sum((x - np.mean(x))**2)
σ_m = np.sqrt(s2 / Sxx)
σ_b = np.sqrt(s2 * (1/N + (np.mean(x)**2)/Sxx))

# Pendiente teórica y centro de masa real
m_teo = (m * g) / L
x_cm_v = (b * L) / (m_v * g)

# -----------------------------
# 4. TABLA DE RESULTADOS
# -----------------------------
tabla = pd.DataFrame({
    "x (m)": x.round(3),
    "F_exp (N)": F_N.round(3),
    "F_teo (N)": F_fit.round(3),
    "Residuo (N)": res.round(4)
})

print("\n===== TABLA DE RESULTADOS =====\n")
print(tabla.to_string(index=False))

# -----------------------------
# 5. RESULTADOS PRINCIPALES
# -----------------------------
print("\n===== CÁLCULOS PRINCIPALES =====")
print(f"Pendiente experimental (m_exp): {m_exp:.5f} ± {σ_m:.5f} N/m")
print(f"Pendiente teórica (m_teo):      {m_teo:.5f} N/m")
print(f"Intercepto (b):                 {b:.5f} ± {σ_b:.5f} N")
print(f"Centro de masa varilla (x_cm_v): {x_cm_v:.4f} m = {x_cm_v*100:.2f} cm")
print(f"Desviación estándar residual:   {np.sqrt(s2):.5f} N")

# -----------------------------
# 6. GRÁFICA
# -----------------------------
plt.figure(figsize=(7,5))
plt.scatter(x, F_N, label="Datos experimentales", color='royalblue')
plt.plot(x, F_fit, 'r-', label="Ajuste lineal")
plt.xlabel("Posición x (m)")
plt.ylabel("Fuerza medida F_B (N)")
plt.title("Relación entre F_B y posición x")
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.show()
