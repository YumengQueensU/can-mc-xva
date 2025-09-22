# [COLAB CELL] Write src/core/models.py
from pathlib import Path
core_dir = Path(PROJECT_ROOT) / "src" / "core"

(core_dir / "models.py").write_text("""\
import numpy as np

def sample_ST_from_Z(S0: float, r: float, q: float, sigma: float, T: float, Z: np.ndarray) -> np.ndarray:
    \"\"\"Risk-neutral GBM terminal sampling:
    S_T = S0 * exp((r-q-0.5*sigma^2)T + sigma*sqrt(T)Z)
    All inputs are annualised (T in years).
    \"\"\"\n    drift = (r - q - 0.5 * sigma ** 2) * T\n    diffu = sigma * np.sqrt(T) * Z\n    return S0 * np.exp(drift + diffu)
""", encoding="utf-8")

print("✅ wrote", core_dir / "models.py")
