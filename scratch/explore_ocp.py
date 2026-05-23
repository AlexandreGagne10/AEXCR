# -*- coding: utf-8 -*-
import json
from pathlib import Path

ckpt_path = Path(r"c:\Users\alexg\Desktop\Clash Royale\resources\CardClassification-checkpoints\010")
meta_path = ckpt_path / "variables" / "_METADATA"

if meta_path.exists():
    content = meta_path.read_bytes()
    try:
        data = json.loads(content.decode('utf-8'))
        print("JSON Type:", type(data))
        if isinstance(data, dict):
            print("Keys:", list(data.keys()))
            # Save it formatted to a file so we can view it
            out_file = Path(r"c:\Users\alexg\Desktop\Clash Royale\scratch\metadata_decoded.json")
            out_file.write_text(json.dumps(data, indent=2), encoding='utf-8')
            print("Wrote formatted JSON metadata to:", out_file)
        else:
            print("Data summary:", str(data)[:1000])
    except Exception as e:
        print("Error decoding json:", e)
