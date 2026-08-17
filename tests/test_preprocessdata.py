import os
import sys

# Make the source package importable from the repo root.
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'pub'))

import numpy as np
from trtpose_handpose.preprocessdata import preprocessdata


def test_print_label_updates_queue():
    p = preprocessdata(None, 21)
    img = np.zeros((100, 100, 3), dtype=np.uint8)
    gesture_type = ["click", "grab", "pinch", "move", "scroll", "rotate", "other"]

    # default state
    assert p.text == "no hand"
    assert len(p.prev_queue) == p.num_frames
    assert p.prev_queue == [0] * p.num_frames

    # feed num_frames - 1 predictions for gesture 2 -> not stable yet
    for _ in range(p.num_frames - 1):
        img = p.print_label(img, 2, gesture_type)
    assert p.text == "no hand"
    assert p.prev_queue[-1] == 2

    # one more frame stabilizes the gesture
    img = p.print_label(img, 2, gesture_type)
    assert p.text == gesture_type[1]  # gesture 2 maps to index 1
    assert p.prev_queue == [2] * p.num_frames


def test_print_label_changes_when_queue_stabilizes():
    p = preprocessdata(None, 21)
    img = np.zeros((100, 100, 3), dtype=np.uint8)
    gesture_type = ["g1", "g2", "g3", "g4", "g5", "g6", "g7"]

    for _ in range(p.num_frames):
        img = p.print_label(img, 3, gesture_type)
    assert p.text == gesture_type[2]

    for _ in range(p.num_frames - 1):
        img = p.print_label(img, 5, gesture_type)
    assert p.text == gesture_type[2]
