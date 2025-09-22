# can-mc-xva
can-mc-xva: Monte Carlo European Option Pricing with CORRA/OIS Discounting and Simplified XVA (CVA, CSA/Netting)

Implemented European option pricing with Black–Scholes benchmark and Monte Carlo (direct terminal sampling under risk-neutral GBM).

Delivered variance reduction (antithetic pairing & control variate on S_T) and an adaptive stopping rule targeting a 95% CI half-width ε, improving efficiency and making precision auditable.

Localised to Canada: used OIS (CORRA) zero-curve for discounting; built simplified CVA via discrete EPE(t) and hazard-rate segments, with CSA/netting assumptions to reduce exposure.

Produced reproducible CSV & figures and a Pillar-3-style report; documented assumptions and validation in a Model Card aligned with model-risk governance practices.

Stack: Python (NumPy/Pandas/Matplotlib/SciPy/PyYAML), Google Colab/Drive.
