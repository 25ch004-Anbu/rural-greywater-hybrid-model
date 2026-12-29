from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from greywater_hybrid.models import simulate_asm1_lite, wetland_pkc_effluent


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--out-dir", default="results")
    out_dir = Path(p.parse_args().out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    qh = np.linspace(0.02, 0.25, 60)
    cod_wl = [wetland_pkc_effluent(320.0, float(q)) for q in qh]
    t = np.linspace(0, 15, 150)
    asm = simulate_asm1_lite(t)
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.3), dpi=180)
    axes[0].plot(qh, cod_wl, lw=2, color="#16a34a", label="Wetland P-k-C*")
    axes[0].axhline(50, color="#dc2626", ls="--", label="Effluent norm 50 mg/L")
    axes[0].set(xlabel="Hydraulic Loading q (m/d)", ylabel="Effluent COD (mg/L)", title="Constructed Wetland Outlet")
    axes[0].legend(fontsize=8)
    axes[0].grid(alpha=0.25)
    axes[1].plot(t, asm["COD_mg_L"], lw=2, color="#2563eb", label="ASM1-lite Effluent COD")
    axes[1].set(xlabel="Time (d)", ylabel="COD (mg/L)", title="Activated Sludge Transient")
    axes[1].legend(fontsize=8)
    axes[1].grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(out_dir / "overview.png", dpi=180, bbox_inches="tight")
    plt.close(fig)
    summary = {"project_id": "D-05", "data_origin": "deterministic_simulation", "wetland_cod_at_0.08": wetland_pkc_effluent(320.0, 0.08), "asm1_ss_cod": float(asm["COD_mg_L"][-1])}
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    (out_dir / "VERIFICATION_REPORT.md").write_text(f"# D-05 Verification Report\n\n- **Wetland COD @ 0.08 m/d:** {summary['wetland_cod_at_0.08']:.2f} mg/L\n- **ASM1-lite SS COD:** {summary['asm1_ss_cod']:.2f} mg/L\n", encoding="utf-8")


if __name__ == "__main__":
    main()
