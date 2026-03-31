import pandas as pd
import numpy as np

# 1. SETUP
required_columns = ['mergeid', 'wave', 'country', 'female', 'dn003_mod', 'age', 'eduyears_mod', 'sphus', 'ep005_', 'co007_', 'thinc_m']
df = pd.read_stata('easyshare_use.dta', columns=required_columns, convert_categoricals=False)

# 2. FILTERING (Ripristiniamo le wave che avevi tu se il campione era quello)
df = df[df['country'] == 16].copy()
df = df[df['wave'].isin([2, 4, 5, 6])]

# 3. MISSING VALUES (Pulizia standard SHARE)
negative_codes = [-15, -14, -13, -12, -11, -10, -9, -7, -3, -2, -1]
for col in df.columns:
    if df[col].dtype in ['float64', 'int64', 'int32', 'float32']:
        df.loc[df[col].isin(negative_codes), col] = np.nan

# Nel file 7.1 - Punto 4
# Pulizia rigorosa: teniamo solo i valori validi di SHARE per la domanda sui consumi
df = df[df['co007_'].between(1, 4)].copy() 

# Creazione variabile
df['fin_stress'] = 5 - df['co007_'] # 1=Facile, 4=Molto Difficile
df['retired'] = (df['ep005_'] == 1).astype(float)
df['log_income'] = np.log1p(df['thinc_m'])

# 5. FORNERO INTENSITY
def calculate_fornero_exposure(row):
    if row['wave'] <= 4: return 0.0
    if row['female'] == 1:
        if row['dn003_mod'] == 1952: return 2.0
        if row['dn003_mod'] == 1953: return 3.0
        if row['dn003_mod'] >= 1954: return 4.0
    else:
        if row['dn003_mod'] == 1952: return 1.0
        if row['dn003_mod'] >= 1953: return 1.5
    return 0.0

df['iv_fornero_intensity'] = df.apply(calculate_fornero_exposure, axis=1)

# 6. EXPORT (Assicuriamoci che 'fin_stress' sia nel dropna)
final_df = df.dropna(subset=['fin_stress', 'retired', 'dn003_mod', 'thinc_m'])
final_df = final_df[final_df['age'].between(50, 69)]
final_df.to_csv('cleaned_liquidity_data.csv', index=False)
print(f"Done! Sample: {len(final_df)}")
