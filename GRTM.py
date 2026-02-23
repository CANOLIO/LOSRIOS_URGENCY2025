import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib.dates as mdates

print("Cargando datos y preparando el lienzo...")

# Cargar el dataset 
df = pd.read_csv('datos_finales_los_rios.csv')
df['fecha'] = pd.to_datetime(df['fecha'])
df['Total'] = pd.to_numeric(df['Total'], errors='coerce')

# Agrupación Mensual
df_mensual = df.groupby(pd.Grouper(key='fecha', freq='ME'))['Total'].sum().reset_index()

# Configuración 
sns.set_theme(style="whitegrid", palette="muted")
plt.figure(figsize=(14, 6)) 

# Trazar la línea principal
sns.lineplot(
    data=df_mensual, 
    x='fecha', 
    y='Total', 
    linewidth=2.5, 
    color='#d9534f', 
    marker='o',      
    markersize=6
)

# Personalización de Títulos y Ejes
plt.title('Evolución de Urgencias Respiratorias en la Región de los Ríos (2021 - 2025)', 
          fontsize=16, fontweight='bold', pad=20)
plt.xlabel('Fecha', fontsize=12)
plt.ylabel('Total de Atenciones Mensuales', fontsize=12)

# Formatear el eje X para que muestre claramente el Año y el Mes
ax = plt.gca()
ax.xaxis.set_major_locator(mdates.YearLocator())
ax.xaxis.set_minor_locator(mdates.MonthLocator())
ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))
plt.xticks(fontsize=11)

# Guardar 
plt.tight_layout()
nombre_archivo = 'evolucion_respiratoria.png'
plt.savefig(nombre_archivo, dpi=300) 
print(f"¡Gráfico guardado exitosamente como {nombre_archivo}!")

plt.show()