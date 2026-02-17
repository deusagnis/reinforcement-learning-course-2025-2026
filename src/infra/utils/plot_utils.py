from pathlib import Path
from typing import Union, List, Optional

import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


def plot_training_curve(
        values: Union[List[float], np.ndarray],
        window_size: Optional[int] = 50,
        title: str = 'Training',
        xlabel: str = 'Episode',
        ylabel: str = 'Reward',
        label: str = 'Reward',
        rolling_label: Optional[str] = None,
        alpha: float = 0.5,
        rolling_alpha: float = 1.0,
        color: str = 'C0',
        rolling_color: str = 'red',
        linewidth: float = 1.0,
        rolling_linewidth: float = 2.0,
        figsize: tuple = (10, 6),
        grid_alpha: float = 0.3,
        save_path: Optional[str] = None,
        show: bool = True,
        style: str = 'whitegrid'
) -> plt.Figure:
    sns.set_theme(style=style)

    fig, ax = plt.subplots(figsize=figsize)

    x_values = np.arange(len(values))
    ax.plot(
        x_values, values, label=label, alpha=alpha,
        color=color, linewidth=linewidth
    )

    if window_size is not None and window_size > 0:
        rolling = compute_rolling_average(values, window_size, True)
        rolling_x = x_values

        if rolling_label is None:
            rolling_label = f'Rolling Avg ({window_size})'

        ax.plot(
            rolling_x, rolling, label=rolling_label,
            alpha=rolling_alpha, color=rolling_color,
            linewidth=rolling_linewidth
        )

    ax.set_title(title, fontsize=14, fontweight='bold')
    ax.set_xlabel(xlabel, fontsize=12)
    ax.set_ylabel(ylabel, fontsize=12)
    ax.grid(True, alpha=grid_alpha)
    ax.legend()

    plt.tight_layout()

    if save_path is not None:
        Path(save_path).parent.mkdir(parents=True, exist_ok=True)
        plt.savefig(save_path, dpi=350, bbox_inches='tight')

    if show:
        plt.show()
    else:
        plt.close(fig)

    return fig


def compute_rolling_average(
        values: Union[List[float], np.ndarray],
        window_size: int = 50,
        save_origin_length: bool = False
) -> np.ndarray:
    values = np.asarray(values)
    if window_size > len(values):
        raise ValueError(f"Window size ({window_size}) larger than data length ({len(values)})")

    weights = np.ones(window_size) / window_size
    conv_mode = 'same' if save_origin_length else 'valid'

    return np.convolve(values, weights, mode=conv_mode)
