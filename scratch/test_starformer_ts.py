# -*- coding: utf-8 -*-
from pathlib import Path
import msgpack
import tensorstore as ts
import numpy as np
import pprint

ckpt_dir = Path(r"c:\Users\alexg\Desktop\Clash Royale\resources\StARformer_3L_v0.8_golem_ai_cnn_blocks__nbc128__ep30__step50__0__20240512_181646\ckpt\003\variables")
checkpoint_file = ckpt_dir / "checkpoint"

if not checkpoint_file.exists():
    print("Checkpoint file not found!")
    exit(1)

content = checkpoint_file.read_bytes()
structure = msgpack.unpackb(content, raw=False)

print("Checkpoint unpacked type:", type(structure))
print("Top-level keys:", list(structure.keys()))

# Recursively extract keys and load shape/mean using TensorStore
def load_tensors(d, prefix=""):
    results = {}
    for k, v in d.items():
        key_path = f"{prefix}{k}"
        if isinstance(v, dict):
            sub_res = load_tensors(v, key_path + ".")
            results.update(sub_res)
        elif isinstance(v, str) and v.startswith("PLACEHOLDER://"):
            placeholder_key = v.split("PLACEHOLDER://")[1]
            # Open with TensorStore
            spec = {
                "driver": "zarr",
                "kvstore": {
                    "driver": "ocdbt",
                    "base": "file:///" + str(ckpt_dir.resolve()).replace("\\", "/"),
                    "path": placeholder_key
                }
            }
            try:
                dataset = ts.open(spec).result()
                arr = dataset.read().result()
                results[placeholder_key] = {
                    "shape": arr.shape,
                    "mean": float(np.mean(arr)),
                    "dtype": str(arr.dtype)
                }
            except Exception as e:
                results[placeholder_key] = {"error": str(e)}
    return results

print("Loading shapes and stats for all variables...")
var_stats = load_tensors(structure)

print(f"\nSuccessfully loaded {len(var_stats)} variables.")
# Print some variables
for k in sorted(list(var_stats.keys()))[:30]:
    print(f"  {k}: {var_stats[k]}")

# Write to text file
out_file = Path(r"c:\Users\alexg\Desktop\Clash Royale\scratch\starformer_vars.txt")
with out_file.open("w", encoding="utf-8") as f:
    pprint.pprint(var_stats, stream=f)
print("Wrote stats to:", out_file)
