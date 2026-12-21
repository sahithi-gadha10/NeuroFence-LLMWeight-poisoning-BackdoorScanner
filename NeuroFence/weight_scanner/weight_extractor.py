"""Extract weight tensors and basic values from a .safetensors model."""
from safetensors import safe_open


def extract_weights(model_path):
    results = []
    with safe_open(str(model_path), framework="pt") as f:
        for name in f.keys():
            tensor = f.get_tensor(name).float()
            results.append({
                "name": name,
                "shape": list(tensor.shape),
                "min": float(tensor.min()),
                "max": float(tensor.max()),
                "mean": float(tensor.mean()),
            })
    return results