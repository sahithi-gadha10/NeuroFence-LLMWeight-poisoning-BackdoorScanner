import os
import numpy as np
import matplotlib.pyplot as plt


def generate_weight_histogram(weights, layer_name, output_dir="results/graphs"):

    os.makedirs(output_dir, exist_ok=True)

    weights = np.asarray(weights).flatten()

    if weights.size == 0:
        raise ValueError("Weight array cannot be empty.")

    plt.figure(figsize=(10, 5))
    plt.hist(weights, bins=50, edgecolor="black")

    plt.title(f"Weight Distribution - {layer_name}")
    plt.xlabel("Weight Values")
    plt.ylabel("Frequency")
    plt.grid(alpha=0.3)

    filename = layer_name.replace(".", "_") + "_histogram.png"
    filepath = os.path.join(output_dir, filename)

    plt.savefig(filepath, dpi=300, bbox_inches="tight")
    plt.close()

    return filepath


if __name__ == "__main__":

    sample_weights = np.random.normal(0, 0.5, 1000)

    result = generate_weight_histogram(
        sample_weights,
        "sample_layer"
    )

    print("Histogram generated successfully:", result)