# -*- coding: utf-8 -*-
from pathlib import Path
import torch

# Base paths
ROOT_DIR = Path(__file__).parents[2].resolve()
RESOURCES_DIR = ROOT_DIR / "resources"
RUNS_DIR = RESOURCES_DIR / "KataCR-master" / "runs"
LOGS_DIR = ROOT_DIR / "logs"
MODELS_DIR = ROOT_DIR / "models"
DATA_DIR = ROOT_DIR / "data"

# Create directories if they do not exist
LOGS_DIR.mkdir(exist_ok=True)
MODELS_DIR.mkdir(exist_ok=True)
DATA_DIR.mkdir(exist_ok=True)

# Device Configuration
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

# ADB Settings
ADB_HOST = "127.0.0.1"
ADB_PORT = 5555  # BlueStacks default port is usually 5555, but check BlueStacks settings if it varies

# Target display settings
TARGET_RESOLUTION = (1080, 2400)  # Width, Height (ratio: 2.22)
TARGET_RATIO_NAME = "2.22"

# Bounding box parameters from constant.py
split_bbox_params = {
    'part1_2.22': (0.835, 0.058, 0.165, 0.038),  # time and head text
    'part2_2.22': (0.020, 0.070, 0.960, 0.690),  # Arena
    'part2_playback_2.22': (0.024, 0.196, 0.954, 0.685),
    'part3_2.22': (0.000, 0.850, 1.000, 0.150),   # hand cards
    'part4_2.22': {
        'up': (0.130, 0.352, 0.747, 0.051)
    }
}

ratio = {
    'part2': (1.57, 1.58),
    '2.22': (2.22, 2.23),
}

part_sizes = {
    'part1': (97, 48),
    'part2': (576, 896),
    'part3': (600, 200),
}

part3_bbox_params = [
    (0.047, 0.590, 0.100, 0.365),  # next card
    (0.222, 0.000, 0.185, 0.745),  # card1
    (0.410, 0.000, 0.185, 0.745),  # card2
    (0.600, 0.000, 0.185, 0.745),  # card3
    (0.785, 0.000, 0.185, 0.745),  # card4
]

part3_elixir_params = (0.262, 0.700, 0.067, 0.160)
