"""Heatmap generation utilities for Black-Scholes Greeks."""

from __future__ import annotations

from pathlib import Path
from typing import Tuple

import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

from .black_scholes import delta, gamma, theta, vega


def _build_mesh(x_range: Tuple[float, float], y_range: Tuple[float, float], points: int) -> tuple:
    x_vals = np.linspace(x_range[0], x_range[1], points)
    y_vals = np.linspace(y_range[0], y_range[1], points)
    return np.meshgrid(x_vals, y_vals)


def _save_heatmap(
    values: np.ndarray,
    x_vals: np.ndarray,
    y_vals: np.ndarray,
    title: str,
    x_label: str,
    y_label: str,
    output_path: Path,
) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    plt.figure(figsize=(10, 6))
    sns.heatmap(
        values,
        cmap="viridis",
        xticklabels=np.round(x_vals, 1),
        yticklabels=np.round(y_vals, 2),
    )
    plt.title(title)
    plt.xlabel(x_label)
    plt.ylabel(y_label)
    plt.tight_layout()
    plt.savefig(output_path, dpi=180)
    plt.close()
    return output_path


def plot_delta_heatmap(
    K: float = 100.0,
    r: float = 0.03,
    sigma: float = 0.20,
    option_type: str = "call",
    s_range: Tuple[float, float] = (50.0, 150.0),
    t_range: Tuple[float, float] = (7.0 / 365.0, 1.0),
    points: int = 40,
    output_path: str = "assets/delta_heatmap.png",
) -> Path:
    """Plot Delta across spot and time-to-expiry grids."""
    S_grid, T_grid = _build_mesh(s_range, t_range, points)
    values = np.vectorize(
        lambda s, t: delta(float(s), K, float(t), r, sigma, option_type)
    )(S_grid, T_grid)
    return _save_heatmap(
        values,
        np.linspace(s_range[0], s_range[1], points),
        np.linspace(t_range[0], t_range[1], points),
        "Call Delta Heatmap",
        "Underlying Price S",
        "Time to Expiry T (years)",
        Path(output_path),
    )


def plot_gamma_heatmap(
    K: float = 100.0,
    r: float = 0.03,
    sigma: float = 0.20,
    s_range: Tuple[float, float] = (50.0, 150.0),
    t_range: Tuple[float, float] = (7.0 / 365.0, 1.0),
    points: int = 40,
    output_path: str = "assets/gamma_heatmap.png",
) -> Path:
    """Plot Gamma across spot and time-to-expiry grids."""
    S_grid, T_grid = _build_mesh(s_range, t_range, points)
    values = np.vectorize(lambda s, t: gamma(float(s), K, float(t), r, sigma))(S_grid, T_grid)
    return _save_heatmap(
        values,
        np.linspace(s_range[0], s_range[1], points),
        np.linspace(t_range[0], t_range[1], points),
        "Gamma Heatmap",
        "Underlying Price S",
        "Time to Expiry T (years)",
        Path(output_path),
    )


def plot_vega_heatmap(
    S: float = 100.0,
    K: float = 100.0,
    r: float = 0.03,
    sigma_range: Tuple[float, float] = (0.05, 0.80),
    t_range: Tuple[float, float] = (7.0 / 365.0, 2.0),
    points: int = 40,
    output_path: str = "assets/vega_heatmap.png",
) -> Path:
    """Plot Vega across volatility and time-to-expiry grids at ATM."""
    sigma_grid, T_grid = _build_mesh(sigma_range, t_range, points)
    values = np.vectorize(lambda sig, t: vega(S, K, float(t), r, float(sig)))(sigma_grid, T_grid)
    return _save_heatmap(
        values,
        np.linspace(sigma_range[0], sigma_range[1], points),
        np.linspace(t_range[0], t_range[1], points),
        "Vega Heatmap (ATM)",
        "Volatility sigma",
        "Time to Expiry T (years)",
        Path(output_path),
    )


def plot_theta_heatmap(
    K: float = 100.0,
    r: float = 0.03,
    sigma: float = 0.20,
    option_type: str = "call",
    s_range: Tuple[float, float] = (50.0, 150.0),
    t_range: Tuple[float, float] = (7.0 / 365.0, 1.0),
    points: int = 40,
    output_path: str = "assets/theta_heatmap.png",
) -> Path:
    """Plot Theta across spot and time-to-expiry grids."""
    S_grid, T_grid = _build_mesh(s_range, t_range, points)
    values = np.vectorize(
        lambda s, t: theta(float(s), K, float(t), r, sigma, option_type)
    )(S_grid, T_grid)
    return _save_heatmap(
        values,
        np.linspace(s_range[0], s_range[1], points),
        np.linspace(t_range[0], t_range[1], points),
        "Call Theta Heatmap",
        "Underlying Price S",
        "Time to Expiry T (years)",
        Path(output_path),
    )
