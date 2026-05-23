# -*- coding: utf-8 -*-
import tensorstore as ts
from pathlib import Path
import numpy as np

ckpt_path = Path(r"c:\Users\alexg\Desktop\Clash Royale\resources\CardClassification-checkpoints\010")
variables_dir = ckpt_path / "variables"

# Let's try to load 'params.conv_init.kernel'
key_name = "params.conv_init.kernel"

spec = {
    "driver": "zarr",
    "kvstore": {
        "driver": "ocdbt",
        "base": "file:///" + str(variables_dir.resolve()).replace("\\", "/"),
        "path": key_name
    }
}

try:
    print(f"Opening tensorstore array for key '{key_name}'...")
    dataset = ts.open(spec).result()
    print("Successfully opened dataset!")
    print("Shape:", dataset.shape)
    print("Dtype:", dataset.dtype)
    arr = dataset.read().result()
    print("Array shape read:", arr.shape)
    print("Array mean:", np.mean(arr))
except Exception as e:
    print("Failed to open with Zarr driver:", e)
