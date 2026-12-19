"""Safe local model loading for NeuroFence."""
from pathlib import Path
from safetensors.torch import load_file


def load_weights(model_path):
    path = Path(model_path)
    if not path.exists():
        raise FileNotFoundError(f"Model file not found: {path}")
    if path.suffix != ".safetensors":
        raise ValueError("Only .safetensors files are supported.")
    return load_file(str(path))