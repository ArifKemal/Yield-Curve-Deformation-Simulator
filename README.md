# Yield-Curve Deformation Simulator & Risk Analytics

This repository features a professional-grade **Yield-Curve Deformation Simulator**, designed to model macroeconomic shocks on US Treasury yield curves and analyze their impact on fixed-income portfolios.

## 🚀 Key Features

- **Base Curve Generation:** Synthesizes a realistic, upward-sloping yield curve using standard US Treasury tenors (1M to 30Y).
- **Mathematical Deformations:** Simulates four critical market scenarios:
  - **Parallel Shift:** Uniform movement across all maturities.
  - **Steepening:** Increase in the spread between long-term and short-term rates.
  - **Flattening:** Narrowing of the spread, often signaling economic cooling.
  - **Butterfly:** Non-parallel shifts affecting the curvature (wings vs. belly).
- **Risk Analytics Engine:** Calculates essential bond metrics including **Macaulay Duration**, **Modified Duration**, **Convexity**, and **DV01** (Dollar Value of a Basis Point).
- **Scenario Analysis:** Provides empirical price impact estimates for simulated interest rate shocks.

## 📊 Visualizations

The simulator produces a high-fidelity 2x2 grid visualization comparing the "Base Curve" against various "Deformed" states, suitable for financial reporting.

![Yield Curve Showcase](yield_curve_showcase.png)

## 🧮 Financial Methodology

### DV01 (Dollar Value of 01)
DV01 measures the price sensitivity of a bond to a 1 basis point (0.01%) change in yield. It is a critical metric for interest rate risk management.
\[ DV01 = \frac{Price \times \text{Modified Duration}}{10,000} \]

### Convexity
While Duration provides a linear approximation of price changes, **Convexity** accounts for the curvature of the price-yield relationship, providing a more accurate estimation for larger rate moves.

## 🛠️ Tech Stack
- **Python 3.x**
- **Pandas & NumPy** (Data Manipulation)
- **Matplotlib & Seaborn** (Static Financial Charting)

---

