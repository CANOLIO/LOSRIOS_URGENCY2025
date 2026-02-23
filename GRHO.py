import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

print("Iniciando análisis de Presión Asistencial (Línea Base 2023-2025)...")

# 1. Cargar datos
df = pd.read_csv('datos_finales_los_rios.csv')
df['fecha'] = pd.to_datetime(df['fecha'])
df['Total'] = pd.to_numeric(df['Total'], errors='coerce')

# 2. Filtrar Cohorte Histórica (Solo nos quedamos con 2023 en adelante)
df_endemic = df[df['fecha'].dt.year >= 2023].copy()

# 3. Extraer el Año y el Mes para agrupar
df_endemic['Año'] = df_endemic['fecha'].dt.year
df_endemic['Mes'] = df_endemic['fecha'].dt.month

# 4. PASO ESTADÍSTICO CLAVE:
# Primero sumamos el total de cada hospital por mes y por año (Ej: Hospital X - Julio 2023 = 500)
agrupado_mes_año = df_endemic.groupby(['NEstablecimiento', 'Año', 'Mes'])['Total'].sum().reset_index()

# Luego calculamos el PROMEDIO de esos años para cada mes (Ej: Hospital X - Promedio de los Julios = 520)
# Así evitamos sesgos de un solo mes anómalo.
estadisticas_hospital = agrupado_mes_año.groupby(['NEstablecimiento', 'Mes'])['Total'].agg(['mean', 'std']).reset_index()

# 5. Filtrar el "Ruido" (Dejar solo los Top 15 Hospitales/SAR/CESFAM más concurridos)
# Calculamos la demanda total promedio anual de cada centro
top_hospitales = estadisticas_hospital.groupby('NEstablecimiento')['mean'].sum().nlargest(15).index
datos_top = estadisticas_hospital[estadisticas_hospital['NEstablecimiento'].isin(top_hospitales)]

# 6. Crear la "Matriz" para el Mapa de Calor (Pivot Table)
matriz_calor = datos_top.pivot(index='NEstablecimiento', columns='Mes', values='mean')

# Reemplazar números de meses por nombres para que sea fácil de leer
nombres_meses = ['Ene', 'Feb', 'Mar', 'Abr', 'May', 'Jun', 'Jul', 'Ago', 'Sep', 'Oct', 'Nov', 'Dic']
matriz_calor.columns = [nombres_meses[i-1] for i in matriz_calor.columns]

# 7. Configuración Visual Profesional
plt.figure(figsize=(14, 8))
sns.set_theme(style="white")

# Crear el Heatmap
ax = sns.heatmap(
    matriz_calor, 
    cmap="YlOrRd",       # Paleta: Amarillo (Bajo) -> Naranja (Medio) -> Rojo (Alto)
    annot=True,          # Mostrar los números en cada celda
    fmt=".0f",           # Sin decimales (no hay medias personas)
    linewidths=.5,       # Líneas separadoras
    cbar_kws={'label': 'Promedio Mensual de Urgencias Respiratorias'}
)

# Títulos y ajustes estéticos
plt.title('Mapa de Calor: Presión Asistencial por Centro de Salud\nPromedio Endémico Mensual (2023-2025)', 
          fontsize=16, fontweight='bold', pad=20)
plt.xlabel('Mes del Año', fontsize=12, fontweight='bold')
plt.ylabel('Centro de Salud', fontsize=12, fontweight='bold')
plt.xticks(fontsize=11)
plt.yticks(fontsize=10)

# Rotar los nombres del eje Y para que se lean bien
plt.yticks(rotation=0) 

plt.tight_layout()
plt.savefig('heatmap_hospitales.png', dpi=300)
print("\n¡Matriz de calor generada y guardada como 'heatmap_hospitales.png'!")
plt.show()