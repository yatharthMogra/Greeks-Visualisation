# QuantTrader Greeks Visualization Lab

This project visualizes Black-Scholes Greeks across realistic parameter grids
to build trading intuition beyond closed-form formulas.

## Visualizing Option Greeks

To build intuition beyond formulas, I generated heatmaps of the main Greeks
across price, volatility, and time-to-expiration.

![Delta Heatmap](assets/delta_heatmap.png)
![Gamma Heatmap](assets/gamma_heatmap.png)
![Vega Heatmap](assets/vega_heatmap.png)
![Theta Heatmap](assets/theta_heatmap.png)

### Delta

Delta measures how much the option price moves when the underlying moves.
In the heatmap:

- Deep in-the-money calls have Delta near 1.
- Deep out-of-the-money calls have Delta near 0.
- At-the-money options sit near 0.5, where directional risk is concentrated.

### Gamma

Gamma measures how fast Delta itself changes. It peaks near at-the-money
regions with short time-to-expiration. That is where small spot moves cause
large shifts in Delta and hedging activity tends to be highest.

### Vega

Vega shows sensitivity to implied volatility. It is strongest around
at-the-money options with moderate maturities, and weaker for deep ITM/OTM
or very short-dated options.

### Theta

Theta captures time decay. Short-dated, at-the-money options usually have the
most negative Theta, meaning value decays fastest as expiry approaches,
all else equal.

### Reproducing the plots

The examples script regenerates all figures in one go:

```bash
python examples/example_greeks_heatmaps.py
```

This script:

- builds grids over price, volatility, and time,
- computes Greeks using analytical formulas in `black_scholes.py`,
- saves PNGs in `assets/`.
