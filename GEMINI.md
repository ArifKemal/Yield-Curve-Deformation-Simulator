# Project Instructions: Yield-Curve Deformation Simulator

This project is a professional-grade financial data science simulator focused on modeling US Treasury yield curve deformations and evaluating their impact on bond portfolio risk.

## Project Overview
- **Purpose**: Simulate macroeconomic shocks (Parallel, Steepening, Flattening, Butterfly) on a base yield curve and calculate key risk metrics (Duration, Convexity, DV01).
- **Core Tech Stack**: Python 3.x, NumPy, Pandas, Matplotlib, Seaborn.
- **Key Concepts**: 
    - **Tenors**: Standard US Treasury maturities from 1 Month (1M) to 30 Years (30Y).
    - **Deformations**: Mathematical shifts applied to the "Base Curve".
    - **Risk Metrics**: Bond pricing, Macaulay/Modified Duration, Convexity, and DV01 (Dollar Value of a Basis Point).

## Workspace Structure
- `step1_base_curve.py`: Logic for generating the initial upward-sloping "Base Curve".
- `step2_deformations.py`: Implementation of 4 macroeconomic shock functions.
- `step3_4_analysis.py`: Integrated script for 2x2 grid visualization and bond risk analytics.
- `README.md`: High-level project documentation for GitHub.
- `yield_curve_showcase.png`: The primary visual output of the simulator.

## Building and Running
- **Running Analysis**: Execute the integrated analysis script to generate results and plots:
  ```powershell
  python step3_4_analysis.py
  ```
- **Dependencies**: Ensure `numpy`, `pandas`, `matplotlib`, and `seaborn` are installed in your environment.

## Development Conventions
- **Functional Logic**: Keep deformation functions pure; they should take a DataFrame and return a new one.
- **Financial Accuracy**: Always validate risk metrics against standard bond pricing formulas. DV01 should be calculated as `(Price * Modified Duration) / 10000`.
- **Visualization**: Use static Matplotlib/Seaborn plots with high DPI (e.g., 100+) and professional color palettes (Seaborn themes) for GitHub-compatible documentation.
- **Tenor Handling**: Always include both a categorical `Label` (e.g., "10Y") and a numerical `Years` (e.g., 10.0) column for calculations.
