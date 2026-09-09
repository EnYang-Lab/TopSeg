import numpy as np

from pathlib import Path
from dataclasses import dataclass


DEFAULT_PATH = Path('/tmp/topseg/default')
H5   = '.h5'
HDF5 = '.hdf5'
TIF  = '.tif'
NPY  = '.npy'
DEFAULT_KEY = 'data'


@dataclass
class Params:
    input_dir:  Path
    output_dir: Path
    temp_dir:   Path
    filetype:   str
    data_key:   str

    client:    str
    n_workers: int

    skip_conversion:   bool
    skip_registration: bool
    use_memmap:        bool

    b_size:     int
    steps:      list[int]
    thresholds: list[float]
    mask_step:  float

    min_size: int
    roi_mask: np.array(dtype=bool)


params = Params(
    input_dir  = DEFAULT_PATH,
    output_dir = DEFAULT_PATH,
    temp_dir   = DEFAULT_PATH,
    filetype   = H5,
    data_key   = DEFAULT_KEY,

    client    = '',
    n_workers = 8,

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
