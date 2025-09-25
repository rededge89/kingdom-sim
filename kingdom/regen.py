from __future__ import annotations
from .core import ResourceVector

def logistic(stock:float, r_eff:float, K:float, harvest:float)->float:
    growth = r_eff * stock * (1.0 - stock / max(K, 1e-6))
    return max(0.0, stock + growth - harvest)
