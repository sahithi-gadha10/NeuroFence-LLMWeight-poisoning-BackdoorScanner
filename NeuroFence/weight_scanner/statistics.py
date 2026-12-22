"""Statistical metrics for model weight tensors."""
import numpy as np


def compute_statistics(values):
    arr = np.asarray(values, dtype=np.float64).ravel()
    return {
        "count": int(arr.size),
        "min": float(arr.min()),
        "max": float(arr.max()),
        "mean": float(arr.mean()),
        "median": float(np.median(arr)),
        "variance": float(arr.var()),
        "std_dev": float(arr.std()),
        "p25": float(np.percentile(arr, 25)),
        "p75": float(np.percentile(arr, 75)),
        "p95": float(np.percentile(arr, 95)),
        "p99": float(np.percentile(arr, 99)),
    }