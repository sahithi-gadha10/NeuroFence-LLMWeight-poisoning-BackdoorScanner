"""Extract metadata from a .safetensors model file."""
from pathlib import Path
from safetensors import safe_open


def extract_metadata(model_path):
    path = Path(model_path)
    layers = []
    total_params = 0
    with safe_open(str(path), framework="pt") as f:
        for name in f.keys():
            shape = list(f.get_slice(name).get_shape())
            count = 1
            for dim in shape:
                count *= dim
            total_params += count
            layers.append({"name": name, "shape": shape, "parameters": count})
    return {
        "model_name": path.stem,
        "file_size_mb": round(path.stat().st_size / (1024 * 1024), 2),
        "total_layers": len(layers),
        "total_parameters": total_params,
        "layers": layers,
    }