import numpy as np
import pandas as pd

#-----------------------------------------------------------
#DATOS: masas (en g) y mediciones de tiempo (en s) cada una
#Se remplanzan los valores de las mediciones dadas 
#------------------------------------------------------------
datos ={
    10:[2.81, 2.94, 2.78, 2.88, 2.88],
    20:[3.25, 3.28, 3.25, 3.28, 3.28],
    30:[3.56, 3.50, 3.63, 3.56, 3.66],
    45:[3.78, 3.72, 3.69, 3.84, 3.81],
    60:[4.16, 4.09, 4.16, 4.12, 4.13],
    80:[4.34, 4.34, 4.34, 4.34, 4.40],
    100:[4.72, 4.75, 4.72, 4.75, 4.75],
    115:[4.84, 4.87, 4.84, 4.88, 4.82],
    125:[5.03, 5.09, 5.00, 5.00, 5.03],
    145:[5.28, 5.22, 5.19, 5.22, 5.22],
    }
resultados= []
for masa_g , tiempos in datos.items():
    #COnvertir de gramos a kilogramos
    masa_kg = masa_g /1000
    t_prom = np.mean(tiempos)

#Promedio tiempos(5 osiclaciones)
    T_prom = t_prom/5  #Périodo promedio(1 osiclación )
    s_T = np.std(tiempos, ddof=1)/5 #Desviación estandár del périodo 
    error_T = s_T / np.sqrt(len(tiempos)) #Error del promedio 
    resultados.append([masa_g,masa_kg, t_prom, T_prom, s_T, error_T])

#Crear dataframe 
df = pd.DataFrame(resultados, columns=["masa_g","masa_kg", "t_prom", "T_prom", "s_T", "error_T"])
#Mostrar tabla
print(df)

#Guardar en excel 
df.to_excel("Resultados_resorte.xlsx", 
index=False)
print("\nArchivo 'Resultados_resorte.xlsx' generado con la tabla.")
