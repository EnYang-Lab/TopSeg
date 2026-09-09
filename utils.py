import h5py
import logging

import numpy as np
import tifffile as tf

from pathlib import Path
from typing import TypeVar
from datetime import datetime
from .params import H5, HDF5, TIF, NPY


log = logging.getLogger(__name__)
T = TypeVar('T')

def read_h5(
    filepath: Path,
    data_key: str
    ) -> np.ndarray:

    with h5py.File(filepath, 'r') as file:
        data = file[data_key][:]
    return np.array(data)

def read_tif(
    filepath: Path
    ) -> np.ndarray:

    data = tf.imread(filepath)
    return np.array(data)

def read_npy(
    filepath: Path
    ) -> np.ndarray:

    data = np.load(filepath)
    return data
    
def read_file(
    filepath: Path,
    ) -> np.ndarray

    if filepath.suffix in [H5, HDF5]:
        return read_h5(filepath, params.data_key)
    if filepath.suffix == TIF:
        return read_tif(filepath)
    if filepath.suffix == NPY:
        return read_npy(filepath)

    log.error('No file data found in %s', str(filepath))
    raise FileNotFoundError

def read_dims(
    filepath: Path,
    ) -> tuple:

    shape = read_file(filepath)
    if len(shape) == 3:
        return shape
    if len(shape) == 2:
        return 1, *shape
    
    log.error('Invalid data shape found in %s: %s', str(filepath), shape)
    raise ValueError

def norm_uint16(
    arr: np.ndarray
    ) -> np.ndarray:

    vmin, vmax = arr.min(), arr.max()
    arr -= vmin
    arr /= (vmax - vmin)
    arr *= 65535
    return arr.astype(np.uint16)

def safe_input(
    prompt: str,
    dtype: type[T]
    ) -> T:

    while True: 
        try:
            response = input(format_log(prompt))
            parsed = dtype(response)
            return parsed
        except (ValueError, TypeError):
            log.info('Input must be of type %s. Try again', dtype)
    return

def format_log(
    message: str
    ) -> str:

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S,%f")[:-3]
    formatted = f"{timestamp} - INFO - {message}"
    return formatted

def format_time(
    delta_t: float
    ) -> str:

    secs = delta_t % 60
    mins = int((delta_t % 3600) // 60)
    hour = int(delta_t // 3600)
    
    if hour > 0:
        return f"{hour}h {mins}m {secs:.2f}s"
    if mins > 0:
        return f"{mins}m {secs:.2f}s"
    else:
        return f"{secs:.2f}s"

