import logging

import numpy as np
import skimage as ski
import suite2p as s2p
import tifffile as tf

from pathlib import Path
from dataclasses import dataclass

######

import os
import sys
import time
import h5py
import math
import shutil
import logging
import multiprocessing

import cv2                   as cv
import zarr                  as zr
import numpy                 as np
import tifffile              as tiff
import matplotlib.pyplot     as plt
import xml.etree.ElementTree as ET

from tqdm                   import tqdm
from dask                   import delayed
from pathlib                import Path
from suite2p.io             import combined
from suite2p.io.h5          import h5py_to_binary
from suite2p.io.tiff        import tiff_to_binary
from suite2p.run_s2p        import run_s2p, default_ops
from suite2p.detection      import detect
from suite2p.extraction     import create_masks_and_extract, enhanced_mean_image, preprocess, oasis
from suite2p.classification import classify, builtin_classfile
from matplotlib.colors      import LogNorm
from distributed            import Client, as_completed
from scipy.ndimage          import maximum_filter, binary_dilation
from skimage.morphology import binary_dilation as bin_d
from skimage.morphology import binary_erosion as bin_e

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

@dataclass
class Params:
    input_dir:  Path | str
    output_dir: Path | str
    temp_dir:   Path | str

    client:    str
    n_workers: int

    skip_conversion:   bool
    skip_registration: bool
    skip_save_tiffs:   bool

    steps:      list[int]   | np.array(dtype=int)
    thresholds: list[float] | np.array(dtype=float)
    mask_step:  float

    min_size: int
    roi_mask: np.array(dtype=bool)


if __name__ == '__main__':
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





    
