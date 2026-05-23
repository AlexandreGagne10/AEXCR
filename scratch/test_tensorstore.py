# -*- coding: utf-8 -*-
from pathlib import Path
import msgpack
import pprint

ckpt_path = Path(r"c:\Users\alexg\Desktop\Clash Royale\resources\CardClassification-checkpoints\010")
checkpoint_file = ckpt_path / "variables" / "checkpoint"

if checkpoint_file.exists():
    try:
        content = checkpoint_file.read_bytes()
        print("checkpoint file size:", len(content))
        data = msgpack.unpackb(content, raw=False)
        print("Successfully unpacked msgpack! Keys:")
        if isinstance(data, dict):
            pprint.pprint(list(data.keys()))
            # Save it formatted to a file so we can view it
            out_file = Path(r"c:\Users\alexg\Desktop\Clash Royale\scratch\checkpoint_decoded.txt")
            out_file.write_text(pprint.pformat(data), encoding='utf-8')
            print("Wrote formatted txt to:", out_file)
        else:
            print("Data type:", type(data))
            print(str(data)[:1000])
    except Exception as e:
        print("Error reading checkpoint file:", e)
