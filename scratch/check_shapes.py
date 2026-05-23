# -*- coding: utf-8 -*-
import json
from pathlib import Path

metadata_path = Path(r"c:\Users\alexg\Desktop\Clash Royale\scratch\metadata_decoded.json")
data = json.loads(metadata_path.read_text(encoding='utf-8'))

tree_meta = data.get("tree_metadata", {})
print("Number of items in tree_metadata:", len(tree_meta))

# Let's inspect the first item
first_key = list(tree_meta.keys())[0]
print("\nFirst key:", first_key)
print("First key value:", json.dumps(tree_meta[first_key], indent=2))

# Let's see if any item contains shape/dtype or array metadata
for k, v in tree_meta.items():
    val_meta = v.get("value_metadata", {})
    keys = list(val_meta.keys())
    if any(x in keys for x in ["shape", "dtype", "metadata"]):
        print(f"Found shapes/dtypes in {k}: {val_meta}")
        break
else:
    print("No shape/dtype found in value_metadata.")
