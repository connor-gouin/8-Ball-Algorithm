# matplotlib_skeleton.py
from __future__ import annotations

from typing import Tuple, Optional
import matplotlib.pyplot as plt
from matplotlib.axes import Axes
from matplotlib.figure import Figure
from matplotlib.patches import Circle
from matplotlib.lines import Line2D
import math


Point = Tuple[float, float]


def new_axes(
    *,
    title: Optional[str] = None,
    xlim: Tuple[float, float] = (-10.0, 10.0),
    ylim: Tuple[float, float] = (-10.0, 10.0),
    grid: bool = True,
    figsize: Tuple[float, float] = (6.0, 6.0),
) -> Tuple[Figure, Axes]:
    """
    Create a new figure/axes with equal aspect ratio.

    Returns
    -------
    (fig, ax)
    """
    fig, ax = plt.subplots(figsize=figsize)
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect("equal", adjustable="box")
    if title:
        ax.set_title(title)
    if grid:
        ax.grid(True, linestyle="--", linewidth=0.5, alpha=0.6)
    return fig, ax


def draw_circle(
    ax: Axes,
    center: Point,
    radius: float,
    *,
    edgecolor: str = "black",
    facecolor: str = "none",
    linewidth: float = 2.0,
    zorder: int = 2,
    **kwargs,
) -> Circle:
    """
    Draw a circle.

    Parameters
    ----------
    ax : matplotlib.axes.Axes
    center : (x, y) center of the circle
    radius : radius (> 0)
    edgecolor, facecolor, linewidth, zorder : styling
    **kwargs : forwarded to matplotlib.patches.Circle

    Returns
    -------
    Circle artist
    """
    if radius <= 0:
        raise ValueError("radius must be positive")

    cx, cy = center
    c = Circle(
        (cx, cy),
        radius,
        edgecolor=edgecolor,
        facecolor=facecolor,
        linewidth=linewidth,
        zorder=zorder,
        **kwargs,
    )
    ax.add_patch(c)
    return c


def draw_segment(
    ax: Axes,
    p1: Point,
    p2: Point,
    *,
    color: str = "black",
    linewidth: float = 2.0,
    linestyle: str = "-",
    marker: Optional[str] = None,
    zorder: int = 3,
    **kwargs,
) -> Line2D:
    """
    Draw a line segment from p1 to p2.

    Parameters
    ----------
    ax : matplotlib.axes.Axes
    p1, p2 : endpoints (x, y)
    color, linewidth, linestyle, marker, zorder : styling
    **kwargs : forwarded to ax.plot (e.g., alpha)

    Returns
    -------
    Line2D artist
    """
    x1, y1 = p1
    x2, y2 = p2
    (line,) = ax.plot(
        [x1, x2],
        [y1, y2],
        color=color,
        linewidth=linewidth,
        linestyle=linestyle,
        marker=marker,
        zorder=zorder,
        **kwargs,
    )
    return line


# ---- Example usage ----
if __name__ == "__main__":
    fig, ax = new_axes(title="Circles & Segments", xlim=(-1, 5), ylim=(-1, 5))
    pr=0.35
    br=0.25
    px=0.0
    py=0.0
    bx=1.0
    by=1.0
    cx=1.0
    cy=4.0

    b_p_len_x = bx-px
    b_p_len_y = by-py
    b_p_len = math.sqrt(b_p_len_x**2 + b_p_len_y**2)
    b_p_ratio_x = b_p_len_x/b_p_len
    b_p_ratio_y = b_p_len_y/b_p_len
    target_x = bx + 2*br*b_p_ratio_x
    target_y = by + 2*br*b_p_ratio_y
    
    # Draw a few circles
    draw_circle(ax, center=(px, py), radius=pr, edgecolor="tab:green", facecolor="tab:green", linewidth=2)
    draw_circle(ax, center=(bx, by), radius=br, edgecolor="tab:orange", facecolor="tab:orange", alpha=0.2)
    draw_circle(ax, center=(cx, cy), radius=br, edgecolor="tab:grey", facecolor="tab:grey", alpha=0.2)
    draw_circle(ax, center=(target_x, target_y), radius=br, edgecolor="tab:grey", facecolor="tab:grey", alpha=0.2)

    # Draw some segments
    draw_segment(ax, (px, py), (target_x, target_y), color="tab:red", linestyle="--", alpha=0.8, marker="o")
    draw_segment(ax, (cx, cy), (target_x, target_y), color="tab:red", linestyle="--", alpha=0.8, marker="o")

    plt.show()
