"""Generate all Greek heatmaps and save images into assets/."""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from quanttrader.visualization import (
    plot_delta_heatmap,
    plot_gamma_heatmap,
    plot_theta_heatmap,
    plot_vega_heatmap,
)


def main() -> None:
    assets_dir = Path(__file__).resolve().parents[1] / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)

    saved_paths = [
        plot_delta_heatmap(output_path=str(assets_dir / "delta_heatmap.png")),
        plot_gamma_heatmap(output_path=str(assets_dir / "gamma_heatmap.png")),
        plot_vega_heatmap(output_path=str(assets_dir / "vega_heatmap.png")),
        plot_theta_heatmap(output_path=str(assets_dir / "theta_heatmap.png")),
    ]

    print("Generated heatmaps:")
    for p in saved_paths:
        print(f"- {p}")


if __name__ == "__main__":
    main()
