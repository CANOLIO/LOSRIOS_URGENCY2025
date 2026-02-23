import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("Generando Heatmap Demográfico-Estacional (2023-2025)...")

# 1. Cargar y preparar datos (Añadimos low_memory=False para evitar el DtypeWarning)
df = pd.read_csv('datos_finales_los_rios.csv', low_memory=False)
df['fecha'] = pd.to_datetime(df['fecha'], errors='coerce')

# Filtramos solo la época endémica
df_endemic = df[df['fecha'].dt.year.isin([2023, 2024, 2025])].copy()
df_endemic['Año'] = df_endemic['fecha'].dt.year
df_endemic['Mes'] = df_endemic['fecha'].dt.month

# 2. Limpiar columnas de edad
columnas_edad = ['Menores_1', 'De_1_a_4', 'De_5_a_14', 'De_15_a_64', 'De_65_y_mas']
for col in columnas_edad:
    df_endemic[col] = pd.to_numeric(df_endemic[col], errors='coerce').fillna(0)

# 3. TRUCO ESTADÍSTICO: Promedio mensual endémico por edad
# Sumamos todo lo que pasó en cada mes de cada año (ej. Junio 2023, Junio 2024...)
agrupado_mes_año = df_endemic.groupby(['Año', 'Mes'])[columnas_edad].sum().reset_index()

# Calculamos el promedio de esos 3 años para tener el "Mes Típico"
promedio_mensual = agrupado_mes_año.groupby('Mes')[columnas_edad].mean().reset_index()

# 4. Preparar la Matriz Pivot (Invertir ejes)
# Convertimos el Mes en el índice y transponemos (.T) para que las edades sean las filas
matriz_edades = promedio_mensual.set_index('Mes').T

# Renombramos para que sea fácil de leer
nombres_limpios = {
    'Menores_1': '< 1 año',
    'De_1_a_4': '1 a 4 años',
    'De_5_a_14': '5 a 14 años',
    'De_15_a_64': '15 a 64 años',
    'De_65_y_mas': '65 y más'
}
matriz_edades.index = matriz_edades.index.map(nombres_limpios)

nombres_meses = ['Ene', 'Feb', 'Mar', 'Abr', 'May', 'Jun', 'Jul', 'Ago', 'Sep', 'Oct', 'Nov', 'Dic']
matriz_edades.columns = nombres_meses

# 5. Configuración Visual
plt.figure(figsize=(12, 5)) # Un poco más bajito que el de hospitales
sns.set_theme(style="white")

ax = sns.heatmap(
    matriz_edades, 
    cmap="PuBuGn",       # Paleta limpia y clínica (Púrpura -> Azul -> Verde)
    annot=True,          # Mostrar números
    fmt=".0f",           # Sin decimales
    linewidths=.5,       
    cbar_kws={'label': 'Promedio de Atenciones Mensuales'}
)

plt.title('Mapa de Calor: Demanda Estacional por Grupo de Edad\nPromedio Endémico (2023-2025)', 
          fontsize=16, fontweight='bold', pad=15)
plt.xlabel('Mes del Año', fontsize=12, fontweight='bold')
plt.ylabel('Rango de Edad', fontsize=12, fontweight='bold')
plt.yticks(rotation=0)

plt.tight_layout()
plt.savefig('heatmap_edades_meses.png', dpi=300)
print("\n¡Heatmap demográfico guardado con éxito!")
plt.show()