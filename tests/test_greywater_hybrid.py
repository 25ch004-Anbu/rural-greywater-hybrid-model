import numpy as np

from greywater_hybrid.models import simulate_asm1_lite, wetland_pkc_effluent


def test_wetland_monotonic_and_asm1_reduces_cod():
    assert wetland_pkc_effluent(320.0, 0.05) < wetland_pkc_effluent(320.0, 0.20)
    res = simulate_asm1_lite(np.linspace(0, 20, 100))
    assert res["COD_mg_L"][-1] < 20.0
