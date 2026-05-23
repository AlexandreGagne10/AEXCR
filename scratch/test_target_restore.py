# -*- coding: utf-8 -*-
import sys
from pathlib import Path
import os
import jax
import jax.numpy as jnp
import orbax.checkpoint as ocp

# Add original KataCR path
sys.path.append(str(Path(r"c:\Users\alexg\Desktop\Clash Royale\resources\KataCR-master")))

from katacr.classification.train import ResNet, ModelConfig, TrainState
from flax.training import train_state
import optax

ckpt_path = Path(r"c:\Users\alexg\Desktop\Clash Royale\resources\CardClassification-checkpoints\010")
variables_path = ckpt_path / "variables"

# Reconstruct target structure
model_cfg = ModelConfig(num_class=11)
model = ResNet(model_cfg)
dummy = jnp.zeros((1, 80, 64, 1)) # HW format from image_size=(64, 80) -> wait, train.py uses dummy shape (batch_size, *image_size[::-1], 1) -> (32, 80, 64, 1)
variables = model.init(jax.random.PRNGKey(0), dummy, train=False)

print("Target variables structure:")
for k, v in variables.items():
    print(f"Key: {k}")
    if isinstance(v, dict):
        print(f"  Sub-keys: {list(v.keys())}")

# Try to restore using StandardCheckpointer with target
checkpointer = ocp.StandardCheckpointer()
try:
    print("\nAttempting standard restore with target...")
    # Wrap target in ocp.args.StandardRestore
    restore_args = ocp.args.StandardRestore(variables)
    restored = checkpointer.restore(os.fspath(variables_path), args=restore_args)
    print("Restore successful!")
    print("Restored keys:", restored.keys())
    if 'params' in restored:
        print("Restored params keys:", list(restored['params'].keys())[:5])
except Exception as e:
    print("Restore with target failed:", e)
    import traceback
    traceback.print_exc()
