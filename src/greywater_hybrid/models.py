"""P-k-C* wetland sizing and ASM1-lite aerobic CSTR dynamics."""
from __future__ import annotations

import numpy as np
from scipy.integrate import solve_ivp


def wetland_pkc_effluent(c_in: float, q_h_m_d: float, k_a_m_d: float = 0.25, c_star: float = 8.0, p_tanks: float = 3.0) -> float:
    return float(c_star + (c_in - c_star) * (1.0 + k_a_m_d / (p_tanks * max(q_h_m_d, 1e-6))) ** (-p_tanks))


def simulate_asm1_lite(t_days: np.ndarray, s_in: float = 320.0, hrt_d: float = 0.5, mu_max: float = 3.0, ks: float = 20.0, y: float = 0.6, b: float = 0.2, srt_d: float = 8.0) -> dict[str, np.ndarray]:
    def rhs(_t: float, z: np.ndarray) -> np.ndarray:
        s, x = max(z[0], 0.0), max(z[1], 0.0)
        mu = mu_max * s / (ks + s)
        ds = (s_in - s) / hrt_d - (mu / y) * x
        dx = (mu - b - 1.0 / srt_d) * x
        return np.array([ds, dx])
    sol = solve_ivp(rhs, (float(t_days[0]), float(t_days[-1])), [s_in, 1500.0], t_eval=t_days)
    return {"t": t_days, "COD_mg_L": np.maximum(sol.y[0], 0.0), "X_mg_L": np.maximum(sol.y[1], 0.0)}
