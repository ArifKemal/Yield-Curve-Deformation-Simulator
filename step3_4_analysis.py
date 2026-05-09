# 3. ADIM: GÖRSELLEŞTİRME (VİTRİN ÇIKTISI)
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

# Verileri tekrar tanımlayalım (Hücre bağımsızlığı için)
tenor_data = {
    "Label": ["1M", "3M", "6M", "1Y", "2Y", "5Y", "10Y", "20Y", "30Y"],
    "Years": [1/12, 3/12, 6/12, 1, 2, 5, 10, 20, 30],
    "Yield": [3.50, 3.70, 3.90, 4.10, 4.30, 4.65, 4.90, 5.15, 5.30]
}
df_base = pd.DataFrame(tenor_data)

# Fonksiyonları hızlıca buraya da alalım
def parallel_shift(df, bps):
    d = df.copy(); d["Yield"] += (bps / 100); return d
def steepening(df, bps):
    d = df.copy(); d["Yield"] += (d["Years"] / d["Years"].max()) * (bps / 100); return d
def flattening(df, bps):
    d = df.copy(); d["Yield"] += (1 - (d["Years"] / d["Years"].max())) * (bps / 100); return d
def butterfly(df, bps):
    d = df.copy(); c = d.iloc[len(d)//2]["Years"]
    dist = (d["Years"] - c); norm = dist**2 / dist.pow(2).max()
    d["Yield"] += (norm - 0.5) * (bps / 100); return d

# Senaryolar
scenarios = [
    (parallel_shift(df_base, 50), "Parallel Shift (+50 bps)", "#e74c3c"),
    (steepening(df_base, 100), "Steepening (+100 bps Spread)", "#2ecc71"),
    (flattening(df_base, 100), "Flattening (+100 bps Short-End)", "#3498db"),
    (butterfly(df_base, 100), "Butterfly (Wings Up, Belly Down)", "#f1c40f")
]

fig, axes = plt.subplots(2, 2, figsize=(15, 12))
axes = axes.flatten()

for i, (df_scen, title, color) in enumerate(scenarios):
    ax = axes[i]
    # Base Curve
    ax.plot(df_base["Years"], df_base["Yield"], label="Base Curve", 
            linestyle="--", color="gray", alpha=0.7, marker='o', markersize=4)
    # Deformed Curve
    ax.plot(df_scen["Years"], df_scen["Yield"], label="Deformed", 
            linewidth=3, color=color, marker='o', markersize=6)
    
    ax.set_title(title, fontsize=14, fontweight='bold')
    ax.set_xlabel("Tenor (Years)")
    ax.set_ylabel("Yield (%)")
    ax.set_xticks(df_base["Years"])
    ax.set_xticklabels(df_base["Label"])
    ax.legend()
    ax.grid(True, which='both', linestyle='--', alpha=0.5)

plt.tight_layout()
plt.savefig("yield_curve_showcase.png")
print("Görselleştirme 'yield_curve_showcase.png' olarak kaydedildi.")

# 4. ADIM: RİSK METRİKLERİ (DV01 VE CONVEXITY)

def calculate_bond_metrics(face_value, coupon_rate, settlement_yield, years_to_maturity, freq=2):
    """Basit bir tahvilin fiyat, duration ve convexity değerlerini hesaplar."""
    y = settlement_yield / 100
    c = coupon_rate / 100
    m = years_to_maturity
    n = m * freq
    coupon_payment = (face_value * c) / freq
    
    times = np.arange(1, n + 1) / freq
    cash_flows = np.array([coupon_payment] * (len(times) - 1) + [coupon_payment + face_value])
    
    # Present Value of Cash Flows
    pv_factors = 1 / (1 + y/freq)**(times * freq)
    pv_cf = cash_flows * pv_factors
    bond_price = np.sum(pv_cf)
    
    # Macaulay Duration
    macaulay_duration = np.sum(times * pv_cf) / bond_price
    # Modified Duration
    modified_duration = macaulay_duration / (1 + y/freq)
    # Convexity
    convexity = np.sum(times * (times + 1/freq) * pv_cf) / (bond_price * (1 + y/freq)**2)
    # DV01 (Dollar Value of 01) - 1 baz puanlık değişim
    dv01 = (bond_price * modified_duration) / 10000
    
    return {
        "Price": bond_price,
        "Mac_Duration": macaulay_duration,
        "Mod_Duration": modified_duration,
        "Convexity": convexity,
        "DV01": dv01
    }

# Örnek: 10 Yıllık, %4 kuponlu tahvil. Mevcut 10Y faizi %4.90 (df_base'den)
ten_year_yield = df_base.loc[df_base["Label"] == "10Y", "Yield"].values[0]
metrics = calculate_bond_metrics(100, 4.0, ten_year_yield, 10)

print("\n--- 10Y Tahvil Risk Analizi ---")
for k, v in metrics.items():
    print(f"{k}: {v:.4f}")

# Senaryo Analizi: +50 bps Parallel Shift durumunda fiyat değişimi
new_yield = ten_year_yield + 0.50
new_metrics = calculate_bond_metrics(100, 4.0, new_yield, 10)

price_change_actual = new_metrics["Price"] - metrics["Price"]
price_change_est = -metrics["DV01"] * 50 # DV01 tahmini

comparison_df = pd.DataFrame({
    "Metric": ["Initial Price", "New Price (+50bps)", "Actual Change", "DV01 Estimated Change"],
    "Value": [metrics["Price"], new_metrics["Price"], price_change_actual, price_change_est]
})

print("\n--- Senaryo Etki Analizi (+50 bps) ---")
print(comparison_df)
