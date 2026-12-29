# `D-05` — Constructed Wetland & Activated Sludge (ASM1) Hybrid Model for Rural Greywater Reuse

![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)
![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)
![Version](https://img.shields.io/badge/version-1.0.0-teal.svg)
![Cost](https://img.shields.io/badge/execution-₹0_open_source-brightgreen.svg)

> **Domain:** Environmental & Wastewater | **Tier:** Intermediate | **Priority Score:** 7.40/10 (Rank #61)  
> **Contribution Class:** `Integration` | **Data Provenance:** `deterministic_simulation`

## Engineering Problem
Small campuses, hostels, and rural towns cannot afford energy-intensive MBR/SBR sewage plants, yet unmanaged greywater contaminates local ponds and groundwater.

## Scope & Implementation Summary
Constructed wetland first-order P-k-C* tank-in-series model vs simplified Activated Sludge Model (ASM1-lite) COD/NH4 removal simulator for rural greywater decentralization.

## Mathematical Model & Governing Equations
- Wetland P-$k$-$C^*$: $\frac{C_{out} - C^*}{C_{in} - C^*} = \left(1 + \frac{k_A}{P \cdot q_H}\right)^{-P}$
- ASM1-lite: $\frac{dS}{dt} = D(S_{in}-S) - \frac{\mu(S)}{Y}X,\ \frac{dX}{dt} = (\mu(S) - b - D_{w})X$

## Verification Plot
![Verification Plot](results/overview.png)



## Quickstart (₹0 Local Reproduction)
```bash
git clone https://github.com/25ch004-Anbu/rural-greywater-hybrid-model.git
cd rural-greywater-hybrid-model
python -m pip install -e ".[dev]"
ruff check src tests
pytest -v
python -m greywater_hybrid.cli --out-dir results
```

## Repository Layout
```text
rural-greywater-hybrid-model/
├── src/greywater_hybrid/          # Pure typed engineering model & CLI
├── tests/                   # Unit tests, conservation & benchmark checks
├── docs/LIMITATIONS.md      # Honest scope, bounds & upgrade path
├── results/                 # Reproducible summary JSON, report & PNG figure
├── .github/workflows/ci.yml # Automated ruff + pytest CI
├── CITATION.cff
├── LICENSE
└── pyproject.toml
```

## Known Limitations & Honest Scope
See [docs/LIMITATIONS.md](docs/LIMITATIONS.md). All computational results are strictly separated from unperformed physical lab measurements; zero experimental/CFD/GPU data is fabricated.

## References
- Kadlec, R. H., & Wallace, S. (2009). *Treatment Wetlands* (2nd ed.). CRC Press.

## Citation
Cite using [`CITATION.cff`](CITATION.cff) — `https://github.com/25ch004-Anbu/rural-greywater-hybrid-model`.
