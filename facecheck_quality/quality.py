"""Fast, dependency-light quality checks for face crops."""

from __future__ import annotations

import numpy as np

def to_gray(image: np.ndarray) -> np.ndarray:
    """Convert an RGB or grayscale image to float grayscale."""
    arr = np.asarray(image, dtype=np.float32)
    if arr.ndim == 3:
        return arr[..., :3] @ np.array([0.299, 0.587, 0.114], dtype=np.float32)
    return arr

def laplacian_variance(image: np.ndarray) -> float:
    """Variance of the discrete Laplacian; higher means sharper."""
    gray = to_gray(image)
    if gray.ndim != 2 or min(gray.shape) < 3:
        return 0.0
    lap = (
        np.roll(gray, 1, 0) + np.roll(gray, -1, 0)
        + np.roll(gray, 1, 1) + np.roll(gray, -1, 1)
        - 4.0 * gray
    )[1:-1, 1:-1]
    return float(lap.var())

def exposure(image: np.ndarray) -> float:
    """Mean luminance on a 0-255 scale."""
    return float(to_gray(image).mean())

def dynamic_range(image: np.ndarray) -> float:
    """Standard deviation of luminance (contrast proxy)."""
    return float(to_gray(image).std())

def quality_report(image, min_sharpness=40.0, min_range=15.0, min_exposure=20.0, max_exposure=235.0):
    """Return a report with an overall ``usable`` flag."""
    sharp, bright, spread = laplacian_variance(image), exposure(image), dynamic_range(image)
    return {
        "sharpness": round(sharp, 2),
        "exposure": round(bright, 2),
        "dynamic_range": round(spread, 2),
        "usable": bool(
            sharp >= min_sharpness and spread >= min_range
            and min_exposure <= bright <= max_exposure
        ),
    }
