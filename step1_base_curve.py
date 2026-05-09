import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Görselleştirme ayarları
sns.set_theme(style="whitegrid")
plt.rcParams['figure.figsize'] = [10, 6]

# 1. ADIM: TABAN EĞRİNİN (BASE CURVE) ÜRETİLMESİ

# Tenor etiketleri ve karşılık gelen yıl değerleri (M: Ay, Y: Yıl)
tenor_data = {
    "Label": ["1M", "3M", "6M", "1Y", "2Y", "5Y", "10Y", "20Y", "30Y"],
    "Years": [1/12, 3/12, 6/12, 1, 2, 5, 10, 20, 30],
    # Normal piyasa koşullarını yansıtan yukarı eğimli (upward sloping) getiri oranları (%)
    "Yield": [3.50, 3.70, 3.90, 4.10, 4.30, 4.65, 4.90, 5.15, 5.30]
}

# DataFrame oluşturma
df_base = pd.DataFrame(tenor_data)

print("Taban Getiri Eğrisi (Base Yield Curve):")
print(df_base)

# İlk görselleştirme (Kontrol amaçlı)
plt.plot(df_base["Years"], df_base["Yield"], marker='o', linestyle='-', color='navy', label='Base Curve')
plt.title("Initial Base Yield Curve (Normal Market Conditions)")
plt.xlabel("Tenor (Years)")
plt.ylabel("Yield (%)")
plt.xticks(df_base["Years"], df_base["Label"])
plt.legend()
plt.show()
