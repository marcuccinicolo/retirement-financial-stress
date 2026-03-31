import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Setup estetico universale
plt.rcParams.update({'font.size': 11, 'figure.figsize': (10, 6), 'grid.alpha': 0.3})

# 1. CARICAMENTO DATI
df_f = pd.read_csv('cleaned_liquidity_data.csv')


# ==========================================================
# GRAFICO 1: FIRST STAGE DISCONTINUITY (RETIREMENT)
# ==========================================================
plt.figure()

cohort_bins = df_f.groupby('dn003_mod')['retired'].mean().reset_index()

plt.scatter(cohort_bins['dn003_mod'], cohort_bins['retired'],
            color='black', s=60, label='Cohort Mean', zorder=3)

sns.regplot(x='dn003_mod', y='retired',
            data=df_f[df_f['dn003_mod'] < 1952],
            scatter=False, color='blue', label='Pre-Reform Trend')

sns.regplot(x='dn003_mod', y='retired',
            data=df_f[df_f['dn003_mod'] >= 1952],
            scatter=False, color='red', label='Post-Reform Trend')

plt.axvline(x=1951.5, color='gray', linestyle='--', linewidth=2)

# posizione intelligente del testo
ymax = cohort_bins['retired'].max()

plt.text(1951.7, ymax*0.9,
         'Fornero Reform Cutoff (1952)',
         color='gray')

plt.title('Figure 1: Probability of Retirement by Birth Cohort (First Stage)', fontweight='bold')
plt.xlabel('Year of Birth')
plt.ylabel('Share of Retired Individuals')

plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()



# ==========================================================
# GRAFICO 2: FINANCIAL STRESS BY BIRTH COHORT (BINNED)
# ==========================================================
plt.figure()

# creare bin di coorte (2 anni)
df_f['cohort_bin'] = (df_f['dn003_mod'] // 2) * 2

cohort_stress = df_f.groupby('cohort_bin')['fin_stress'].mean().reset_index()

plt.scatter(cohort_stress['cohort_bin'], cohort_stress['fin_stress'],
            color='black', s=70, label='Cohort Mean', zorder=3)

sns.regplot(x='dn003_mod', y='fin_stress',
            data=df_f[df_f['dn003_mod'] < 1952],
            scatter=False, color='blue', label='Pre-Reform Trend')

sns.regplot(x='dn003_mod', y='fin_stress',
            data=df_f[df_f['dn003_mod'] >= 1952],
            scatter=False, color='red', label='Post-Reform Trend')

plt.axvline(x=1951.5, color='gray', linestyle='--', linewidth=2)

ymax = cohort_stress['fin_stress'].max()

plt.text(1952.2, ymax*0.90,
         'Fornero Reform Cutoff',
         color='gray')

plt.title('Figure 2: Average Financial Stress by Birth Cohort', fontweight='bold')
plt.xlabel('Year of Birth')
plt.ylabel('Average Financial Stress')

plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()


print("Tutti i plot sono stati generati con successo!")

