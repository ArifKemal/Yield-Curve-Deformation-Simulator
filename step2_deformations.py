import pandas as pd
import numpy as np

# 2. ADIM: DEFORMASYON FONKSİYONLARININ YAZILMASI

def parallel_shift(df, bps):
    """Tüm vade noktalarını aynı oranda (baz puan) kaydırır."""
    df_new = df.copy()
    df_new["Yield"] = df_new["Yield"] + (bps / 100)
    return df_new

def steepening(df, bps):
    """
    Eğriyi dikleştirir: Kısa vadeler sabit kalır/düşer, 
    uzun vadeler artar. (Pivot: 2Y)
    """
    df_new = df.copy()
    # Basit bir lineer eğim artışı: (Years / Max_Years) * bps
    max_years = df_new["Years"].max()
    df_new["Yield"] = df_new["Yield"] + (df_new["Years"] / max_years) * (bps / 100)
    return df_new

def flattening(df, bps):
    """
    Eğriyi yataylaştırır: Kısa vadeler artar, 
    uzun vadeler sabit kalır/düşer. (Pivot: 30Y)
    """
    df_new = df.copy()
    # Basit bir lineer eğim azalışı: (1 - (Years / Max_Years)) * bps
    max_years = df_new["Years"].max()
    df_new["Yield"] = df_new["Yield"] + (1 - (df_new["Years"] / max_years)) * (bps / 100)
    return df_new

def butterfly(df, bps):
    """
    Kelebek deformasyonu: Kısa ve uzun vadeler artarken, 
    orta vade (göbek) düşer.
    Quadratic bir fonksiyon (parabol) kullanarak simüle edelim.
    """
    df_new = df.copy()
    # Merkeze (örneğin 5Y-10Y arası) baskı yapan parabolik bir yapı
    # f(x) = a(x - center)^2 + offset tarzı bir mantıkla göbeği aşağı çekeriz
    center = 5.0
    # normalize ederek orta noktayı 0 yapalım
    dist = (df_new["Years"] - center)
    # Kanatlar yükselir, merkez düşer
    shift = (dist**2 / dist.max()**2 - 0.5) * (bps / 100)
    df_new["Yield"] = df_new["Yield"] + shift
    return df_new

# Örnek kullanım ve test verileri
tenor_data = {
    "Label": ["1M", "3M", "6M", "1Y", "2Y", "5Y", "10Y", "20Y", "30Y"],
    "Years": [1/12, 3/12, 6/12, 1, 2, 5, 10, 20, 30],
    "Yield": [3.50, 3.70, 3.90, 4.10, 4.30, 4.65, 4.90, 5.15, 5.30]
}
df_base = pd.DataFrame(tenor_data)

# Senaryoları üretelim
df_parallel = parallel_shift(df_base, 50)  # +50 bps
df_steep = steepening(df_base, 100)      # +100 bps spread artışı
df_flat = flattening(df_base, 100)       # +100 bps kısa vade artışı
df_butter = butterfly(df_base, 50)       # 50 bps kanat hareketi

print("Deformasyonlar Uygulandı.")
print("\nParallel Shift (İlk 3 Satır):\n", df_parallel.head(3))
print("\nSteepening (Son 3 Satır):\n", df_steep.tail(3))
