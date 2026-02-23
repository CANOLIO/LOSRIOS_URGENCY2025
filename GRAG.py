import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

print("Cargando datos para análisis estadístico avanzado...")

df = pd.read_csv('datos_finales_los_rios.csv')
df['fecha'] = pd.to_datetime(df['fecha'])
df['Año'] = df['fecha'].dt.year
df['Mes'] = df['fecha'].dt.month

df = df[df['Año'].isin([2021, 2022, 2023, 2024, 2025])]

columnas_edad = ['Menores_1', 'De_1_a_4', 'De_5_a_14', 'De_15_a_64', 'De_65_y_mas']
for col in columnas_edad:
    df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)

df['Periodo'] = df['Año'].apply(lambda x: 'Pandemia (2021-2022)' if x <= 2022 else 'Endemia (2023-2025)')

# TRUCO ESTADÍSTICO MEJORADO: Agrupamos por Año Y MES. 
# Esto nos da una "muestra" de meses para poder calcular varianza.
agrupado_mes = df.groupby(['Año', 'Mes', 'Periodo'])[columnas_edad].sum().reset_index()

# Para comparar peras con peras, anualizamos cada mes (multiplicamos por 12)
# Así mantenemos la escala de tu gráfico anterior, pero preservando la varianza de la muestra.
for col in columnas_edad:
    agrupado_mes[col] = agrupado_mes[col] * 12

df_largo = pd.melt(agrupado_mes, id_vars=['Periodo', 'Año', 'Mes'], value_vars=columnas_edad,
                   var_name='Grupo Etario', value_name='Atenciones Proyectadas Anuales')

nombres_limpios = {
    'Menores_1': '< 1 año',
    'De_1_a_4': '1 a 4 años',
    'De_5_a_14': '5 a 14 años',
    'De_15_a_64': '15 a 64 años',
    'De_65_y_mas': '65 y más'
}
df_largo['Grupo Etario'] = df_largo['Grupo Etario'].map(nombres_limpios)

sns.set_theme(style="whitegrid")
plt.figure(figsize=(12, 7))

# Seaborn calculará el CI (Intervalo de Confianza) automáticamente
ax = sns.barplot(
    data=df_largo,
    x='Grupo Etario',
    y='Atenciones Proyectadas Anuales',
    hue='Periodo',
    palette=['#e74c3c', '#2ecc71'],
    capsize=0.1,      # Le pone "tapitas" a las barras de error
    err_kws={'linewidth': 1.5} # Grosor de la línea de error
)

plt.title('Promedio Anual de Urgencias con Intervalo de Confianza (95%)\nEfecto Pandemia vs Normalidad Endémica', 
          fontsize=16, fontweight='bold', pad=15)
plt.xlabel('Rango de Edad', fontsize=12, fontweight='bold')
plt.ylabel('Atenciones Estimadas por Año', fontsize=12, fontweight='bold')

plt.tight_layout()
plt.savefig('grafico_edades_IC.png', dpi=300)
print("\n¡Gráfico con Intervalos de Confianza guardado!")
plt.show()

# --- EXTRAS PARA TU PORTAFOLIO: Prueba T de Student ---
print("\n--- TEST DE SIGNIFICANCIA ESTADÍSTICA (GRUPO 15-64 AÑOS) ---")
datos_pandemia = df_largo[(df_largo['Periodo'] == 'Pandemia (2021-2022)') & (df_largo['Grupo Etario'] == '15 a 64 años')]['Atenciones Proyectadas Anuales']
datos_endemia = df_largo[(df_largo['Periodo'] == 'Endemia (2023-2025)') & (df_largo['Grupo Etario'] == '15 a 64 años')]['Atenciones Proyectadas Anuales']

# Realizamos un T-test independiente
t_stat, p_val = stats.ttest_ind(datos_pandemia, datos_endemia, equal_var=False)
print(f"Valor P (p-value): {p_val:.5f}")
if p_val < 0.05:
    print("Conclusión: La diferencia en el grupo de 15 a 64 años es ESTADÍSTICAMENTE SIGNIFICATIVA.")
else:
    print("Conclusión: La diferencia podría deberse al azar.")