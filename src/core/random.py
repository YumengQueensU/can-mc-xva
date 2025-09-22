# [COLAB CELL] Write src/core/randoms.py
from pathlib import Path
core_dir = Path(PROJECT_ROOT) / "src" / "core"
core_dir.mkdir(parents=True, exist_ok=True)

(core_dir / "randoms.py").write_text("""\
import numpy as np

def make_rng(seed=None):
    \"\"\"Create a NumPy Generator for reproducible randomness.\"\"\"\n    return np.random.default_rng(seed)

def generate_Z(M: int, seed=None, antithetic: bool = False) -> np.ndarray:
    \"\"\"Generate standard normal draws; optionally use antithetic pairing.
    Args:
        M: number of draws
        seed: random seed
        antithetic: if True, pair each Z with -Z to reduce variance
    Returns:
        np.ndarray shape (M,)
    \"\"\"\n    rng = make_rng(seed)\n    if antithetic:\n        m2 = (M + 1) // 2\n        Z = rng.standard_normal(m2)\n        Z = np.concatenate([Z, -Z])[:M]\n    else:\n        Z = rng.standard_normal(M)\n    return Z
""", encoding="utf-8")

print("✅ wrote", core_dir / "randoms.py")

