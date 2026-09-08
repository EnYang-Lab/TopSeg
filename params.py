import logging

import numpy as np
import suite2p as s2p

from pathlib import Path
from dataclasses import dataclass


@dataclass
class Params:
    input_dir:  Path | str
    output_dir: Path | str
    temp_dir:   Path | str

    client:    str
    n_workers: int

    skip_conversion:   bool
    skip_registration: bool
    use_memmap:        bool

    steps:      list[int]   | np.array(dtype=int)
    thresholds: list[float] | np.array(dtype=float)
    mask_step:  float

    min_size: int
    roi_mask: np.array(dtype=bool)


params = Params(
    input_dir  = '',
    output_dir = '',
    temp_dir   = '',

    client    = '',
    n_workers = 4,

    skip_conversion   = False,
    skip_registration = False,
    skip_save_tiffs   = False,

    steps      = [10000, 2500, 1000, 500, 250, 100],
    thresholds = [1, 2, 3],
    mask_step  = 0.25,

    min_size = 5,
    roi_mask = np.array([
        [0, 1, 1, 1, 0],
        [1, 1, 1, 1, 1],
        [1, 1, 1, 1, 1],
        [1, 1, 1, 1, 1],
        [0, 1, 1, 1, 0]
    ])
)
