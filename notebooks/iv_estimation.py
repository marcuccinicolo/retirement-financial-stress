import pandas as pd
import numpy as np
from linearmodels.iv import IV2SLS
from statsmodels.formula.api import ols

# 1. CARICAMENTO DATI (Ora coerente con fin_stress)
df_f = pd.read_csv('cleaned_liquidity_data.csv')
df_f['constant'] = 1.0

# Controlli standard
controls = ['constant', 'age', 'eduyears_mod', 'sphus', 'log_income']

# 2. MODELLO IV PRINCIPALE (Uso della variabile originale del paper)
# Usiamo 'fin_stress' che abbiamo creato nel file 7.1
res_main = IV2SLS(df_f['fin_stress'], 
                  df_f[controls], 
                  df_f['retired'], 
                  df_f['iv_fornero_intensity']).fit(cov_type='robust')

# 3. MODELLO DI ETEROGENEITÀ (Interazione con Istruzione)
median_edu = df_f['eduyears_mod'].median()
df_f['low_edu'] = (df_f['eduyears_mod'] <= median_edu).astype(int)
df_f['retired_lowedu'] = df_f['retired'] * df_f['low_edu']
df_f['iv_lowedu'] = df_f['iv_fornero_intensity'] * df_f['low_edu']

res_inter = IV2SLS(df_f['fin_stress'], 
                   df_f[controls + ['low_edu']], 
                   df_f[['retired', 'retired_lowedu']], 
                   df_f[['iv_fornero_intensity', 'iv_lowedu']]).fit(cov_type='robust')

# --- OUTPUT ---

print("=== TABELLA 2.1: DESCRIPTIVE STATISTICS ===")
print(df_f[['age', 'eduyears_mod', 'sphus', 'log_income', 'retired', 'fin_stress']].describe().T[['mean', 'std', 'min', 'max']].round(3))

print("\n=== DIAGNOSTICA FIRST STAGE ===")
f_stat = res_main.first_stage.diagnostics['f.stat'].iloc[0]
print(f"First-Stage F-statistic: {f_stat:.2f}")

print("\n=== TABELLA 5.1: MAIN IV ESTIMATES ===")
def get_stars(p):
    return "***" if p < 0.01 else "**" if p < 0.05 else "*" if p < 0.1 else ""

print(f"{'Variable':<20} {'Coeff.':<10} {'Std.Err.':<10} {'P-val':<10}")
for var in ['retired', 'log_income', 'sphus', 'eduyears_mod']:
    b, se, p = res_main.params[var], res_main.std_errors[var], res_main.pvalues[var]
    print(f"{var:<20} {b:7.4f}{get_stars(p):<3} ({se:.4f})  {p:.4f}")

print("\n=== TABELLA 5.2: HETEROGENEITY (INTERACTION) ===")
print(res_inter.summary.tables[1])

# 4. ROBUSTNESS CHECKS
print("\n=== SECTION 8: ROBUSTNESS CHECKS ===")

# Test 1: Senza SPHUS (Bad Control check)
controls_no_health = ['constant', 'age', 'eduyears_mod', 'log_income']
res_robust = IV2SLS(df_f['fin_stress'], df_f[controls_no_health], 
                    df_f['retired'], df_f['iv_fornero_intensity']).fit(cov_type='robust')

print(f"Coefficiente 'Retired' senza SPHUS: {res_robust.params['retired']:.4f} {get_stars(res_robust.pvalues['retired'])}")

# Test 2: Reduced Form
reduced_form = ols("fin_stress ~ iv_fornero_intensity + age + eduyears_mod + log_income", data=df_f).fit()
print(f"Reduced Form - Coeff Fornero Intensity: {reduced_form.params['iv_fornero_intensity']:.4f}")
print(f"Reduced Form - P-value: {reduced_form.pvalues['iv_fornero_intensity']:.4f}")