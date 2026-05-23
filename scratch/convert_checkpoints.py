# -*- coding: utf-8 -*-
from pathlib import Path
import msgpack
import tensorstore as ts
import numpy as np
import torch
import os

def convert_jax_to_pytorch(variables_dir, output_pt_path):
    checkpoint_file = Path(variables_dir) / "checkpoint"
    if not checkpoint_file.exists():
        print(f"Error: Checkpoint file not found in {variables_dir}")
        return False

    content = checkpoint_file.read_bytes()
    structure = msgpack.unpackb(content, raw=False)

    print(f"\n--- Converting checkpoint: {variables_dir} ---")
    
    # Recursive helper to load tensors
    flat_weights = {}
    def load_tensors(d, prefix=""):
        for k, v in d.items():
            key_path = f"{prefix}{k}"
            if isinstance(v, dict):
                load_tensors(v, key_path + ".")
            elif isinstance(v, str) and v.startswith("PLACEHOLDER://"):
                placeholder_key = v.split("PLACEHOLDER://")[1]
                # Open with TensorStore
                spec = {
                    "driver": "zarr",
                    "kvstore": {
                        "driver": "ocdbt",
                        "base": "file:///" + str(Path(variables_dir).resolve()).replace("\\", "/"),
                        "path": placeholder_key
                    }
                }
                try:
                    dataset = ts.open(spec).result()
                    arr = dataset.read().result()
                    flat_weights[placeholder_key] = arr
                except Exception as e:
                    print(f"Error loading {placeholder_key}: {e}")
    
    load_tensors(structure)
    print(f"Loaded {len(flat_weights)} variables from JAX checkpoint.")

    # Convert to PyTorch state dict with necessary transpositions
    pytorch_state_dict = {}
    for jax_key, arr in flat_weights.items():
        tensor = torch.from_numpy(arr)
        
        # Determine transpose rules
        if jax_key.endswith(".kernel"):
            if tensor.dim() == 4:
                # Conv kernel: JAX (H, W, I, O) -> PyTorch (O, I, H, W)
                # Permute (3, 2, 0, 1)
                tensor = tensor.permute(3, 2, 0, 1)
            elif tensor.dim() == 2:
                # Dense kernel: JAX (I, O) -> PyTorch (O, I)
                # Permute (1, 0)
                tensor = tensor.permute(1, 0)
        elif jax_key.endswith(".embedding"):
            # Embedding weight: JAX (num_embeddings, embedding_dim) -> PyTorch (num_embeddings, embedding_dim)
            # No transpose needed
            pass
        
        pytorch_state_dict[jax_key] = tensor

    # Ensure output directory exists
    output_pt_path = Path(output_pt_path)
    output_pt_path.parent.mkdir(parents=True, exist_ok=True)
    
    # Save the PyTorch state dict
    torch.save(pytorch_state_dict, output_pt_path)
    print(f"Successfully converted and saved PyTorch state dict to: {output_pt_path}")
    return True

if __name__ == "__main__":
    # 1. Card Classification Checkpoint
    card_variables_dir = r"c:\Users\alexg\Desktop\Clash Royale\resources\CardClassification-checkpoints\010\variables"
    card_output = r"c:\Users\alexg\Desktop\Clash Royale\models\classifiers\card_classifier.pt"
    convert_jax_to_pytorch(card_variables_dir, card_output)

    # 2. Elixir Classification Checkpoint
    elixir_variables_dir = r"c:\Users\alexg\Desktop\Clash Royale\resources\ElixirClassification-checkpoints\010\variables"
    elixir_output = r"c:\Users\alexg\Desktop\Clash Royale\models\classifiers\elixir_classifier.pt"
    convert_jax_to_pytorch(elixir_variables_dir, elixir_output)

    # 3. StARformer Policy Checkpoint
    starformer_variables_dir = r"c:\Users\alexg\Desktop\Clash Royale\resources\StARformer_3L_v0.8_golem_ai_cnn_blocks__nbc128__ep30__step50__0__20240512_181646\ckpt\003\variables"
    starformer_output = r"c:\Users\alexg\Desktop\Clash Royale\models\policy\starformer.pt"
    convert_jax_to_pytorch(starformer_variables_dir, starformer_output)
