"""Flag layers whose weight statistics differ from the rest of the model."""
import numpy as np


def detect_anomalies(layer_stats, threshold=2.5):
    """layer_stats: list of dicts with 'name' and 'std_dev' (from statistics.py)."""
    if len(layer_stats) < 3:
        return {"suspicious_layers": [], "anomalies_found": 0}

    stds = np.array([layer["std_dev"] for layer in layer_stats])
    mean = stds.mean()
    spread = stds.std()
    if spread == 0:
        return {"suspicious_layers": [], "anomalies_found": 0}

    suspicious = []
    for layer, value in zip(layer_stats, stds):
        z_score = abs(value - mean) / spread
        if z_score > threshold:
            suspicious.append({
                "name": layer["name"],
                "std_dev": float(value),
                "z_score": round(float(z_score), 2),
            })
    return {
        "suspicious_layers": suspicious,
        "anomalies_found": len(suspicious),
    }