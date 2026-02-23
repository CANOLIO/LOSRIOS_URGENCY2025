import pandas as pd
import os

# Ruta ajustada a tu entorno
path = '/Users/fabian/Desktop/Cosas cientificas/DSC/ATENCIONURGENCIAS' 
archivos = sorted([f for f in os.listdir(path) if f.endswith('.csv')])

print("===================================================")
print("INICIANDO AUDITORÍA PROFUNDA DE INTEGRIDAD DE DATOS")
print("===================================================\n")

# ---------------------------------------------------------
# FASE 1: AUDITORÍA DE ESQUEMAS (Tu código original mejorado)
# ---------------------------------------------------------
print("▶ FASE 1: VERIFICACIÓN DE COLUMNAS POR AÑO")
resumen_columnas = {}

for archivo in archivos:
    ruta = os.path.join(path, archivo)
    df_headers = pd.read_csv(ruta, sep=';', encoding='latin-1', nrows=0)
    columnas = df_headers.columns.tolist()
    resumen_columnas[archivo] = columnas
    print(f"  {archivo:<30} | {len(columnas):<2} columnas")

# ---------------------------------------------------------
# FASE 2: AUDITORÍA SEMÁNTICA (El Misterio del COVID en 2021)
# ---------------------------------------------------------
print("\n▶ FASE 2: BÚSQUEDA DE CAUSAS RESPIRATORIAS EN 2021")
ruta_2021 = os.path.join(path, 'AtencionesUrgencia2021.csv')

# Cargamos solo las columnas relevantes para no saturar la memoria
df_2021 = pd.read_csv(ruta_2021, sep=';', encoding='latin-1', 
                      usecols=['IdEstablecimiento', 'NEstablecimiento', 'GlosaCausa'],
                      dtype={'IdEstablecimiento': str}) # Prevenimos el DtypeWarning

causas_2021 = df_2021['GlosaCausa'].dropna().unique()

# Buscamos variaciones de escritura, incluyendo el código U07 (Código CIE-10 para COVID-19)
palabras_clave_clinicas = ['COVID', 'SARS', 'CORONA', 'VIRUS', 'RESPIRATORIA', 'NEUMONIA', 'INFLUENZA', 'BRONQUITIS', 'U07']
causas_encontradas = [c for c in causas_2021 if any(palabra in str(c).upper() for palabra in palabras_clave_clinicas)]

for causa in causas_encontradas:
    print(f"  - {causa}")

# ---------------------------------------------------------
# FASE 3: AUDITORÍA GEOGRÁFICA (Rescate de Hospitales)
# ---------------------------------------------------------
print("\n▶ FASE 3: BÚSQUEDA DE ESTABLECIMIENTOS POR COMUNA (2021)")
# Nombres de todas las comunas para buscar coincidencias de texto
comunas_estrategicas = 'VALDIVIA|CORRAL|LANCO|LOS LAGOS|MÁFIL|MARIQUINA|PAILLACO|PANGUIPULLI|LA UNIÓN|FUTRONO|LAGO RANCO|RÍO BUENO'

# Filtramos filas donde el nombre del establecimiento contenga alguna de las comunas
hospitales_sospechosos = df_2021[df_2021['NEstablecimiento'].str.contains(comunas_estrategicas, case=False, na=False)]
hospitales_unicos = hospitales_sospechosos[['IdEstablecimiento', 'NEstablecimiento']].drop_duplicates()

print(f"  Se encontraron {len(hospitales_unicos)} establecimientos coincidentes con la zona geográfica:\n")
for _, row in hospitales_unicos.iterrows():
    print(f"  ID: {row['IdEstablecimiento']:<7} | Nombre: {row['NEstablecimiento']}")

print("\n===================================================")
print("AUDITORÍA FINALIZADA")
print("===================================================")