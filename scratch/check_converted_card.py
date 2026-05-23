# -*- coding: utf-8 -*-
import torch

elixir_weights = torch.load(r"c:\Users\alexg\Desktop\Clash Royale\models\classifiers\elixir_classifier.pt")
print("Elixir Classifier state dict keys and shapes:")
for k in sorted(elixir_weights.keys()):
    print(f"  {k}: shape={elixir_weights[k].shape}")
