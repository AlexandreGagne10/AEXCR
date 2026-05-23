# -*- coding: utf-8 -*-

# Card list for 2.6 Hog Rider cycle deck, including evolutionary versions and empty slot.
CARD_CLASSES = [
    "cannon",
    "empty",
    "fireball",
    "hog-rider",
    "ice-golem",
    "ice-spirit",
    "ice-spirit-evolution",
    "musketeer",
    "skeletons",
    "skeletons-evolution",
    "the-log"
]

CARD_TO_IDX = {card: idx for idx, card in enumerate(CARD_CLASSES)}
IDX_TO_CARD = {idx: card for idx, card in enumerate(CARD_CLASSES)}

# Card elixir costs
ELIXIR_COSTS = {
    "cannon": 3,
    "empty": 0,
    "fireball": 4,
    "hog-rider": 4,
    "ice-golem": 2,
    "ice-spirit": 1,
    "ice-spirit-evolution": 1,
    "musketeer": 4,
    "skeletons": 1,
    "skeletons-evolution": 1,
    "the-log": 2
}

# The active playable cards in the deck (excluding special states like empty)
DECK_CARDS = [
    "cannon",
    "fireball",
    "hog-rider",
    "ice-golem",
    "ice-spirit",
    "musketeer",
    "skeletons",
    "the-log"
]

def get_elixir_cost(card_name):
    return ELIXIR_COSTS.get(card_name, 0)
