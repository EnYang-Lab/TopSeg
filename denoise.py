import h5py

import tifffile as tf
import mathplotlib as mpl
import multiprocessing as mp
import mathplotlib.pyplot as plt

from tqdm import tqdm
from pathlib import Path
from functools import partial
from .utils import read_file, read_dims
from .params import Params, params, H5, HDF5, TIF, NPY


def scan_intensities(
    filepath: Path
    steps:    list[int]
    ) -> list, list, list, list:

    data = read_file(filepath).ravel()
    means, stdvs, hists, edges = [], [], [], []

    for n in range(len(steps)):
        bins = np.linspace(0, steps[n], 100)

        means.append(np.mean(data))
        stdvs.append(np.std(data))
        hists.append(np.histogram(data, range=(0, steps[n]), bins=bins)[0])
        edges.append((bins[0], bins[1]))
    return means, stdvs, hists, edges

def batch_scan(
    filepaths: list[Path],
    steps:     list[int]
    indices:   list[int]
    ) -> list:

    distributions = []
    for i in indices:
        distributions.append(i, scan_intensities(filepaths[i], steps))
    return distributions

def graph_distributions(
        distributions: list,
        params: Params
    ) -> None:

    plt.figure()
    for i in range(len(params.steps)):
        means = [d[0][i] for d in distributions]
        stdvs = [d[1][i] for d in distributions]
        hists = [d[2][i] for d in distributions]
        edges = distributions[0][3][i]

        plt.subplot(3, 2, i+1)
        plt.imshow(
            hists,
            aspect='auto',
            cmap='inferno',
            origin='upper',
            interpolator='nearest',
            extent=[edges[0], edges[1], 0, Lt],
            norm=mpl.colors.LogNorm(vmin=1, vmax=hists.max())
        )
        plt.colorbar(label='Log(Count)', cmap='inferno')

        markers = [0]*len(means)
        for j in range(len(params.thresholds)):
            visible = True
            for jj in range(len(means)):
                markers[jj] = means[jj] + params.thresholds[j] * stdvs[jj]
                if markers[jj] > params.steps[i]:
                    visible = False
            if visible:
                plt.scatter(
                    markers,
                    np.arange(Lt) + 0.5,
                    color='green',
                    marker='-',
                    s=0.25,
                    edgecolor='none'
                    alpha=0.25*params.thresholds[j]
                )

        plt.suptitle('Rasterized Intensity Heatmap of Pixel Intensities Across Frames')
        plt.tight_layout()
        plt.savefig(params.ouput_dir / 'rasterized_intensity_heatmap.png', dpi=600)
    return

def find_threshold(
    params: Params = params,
    ) -> float:

    files = sorted([f for f in params.input_dir if f.suffix == params.filetype])
    Lz, Ly, Lx = read_dims(files[0])
    Lt = len(files)
    
    log.info('Building intensity distributions across %s frames', Lt)
    q, r = divmod(Lt, params.b_size)
    Lb = q + 1 if r > 0 else q
    batches = [range(b*params.b_size, min((b+1)*params.b_size, Lt)) for b in range(Lb)]
    pfxn = partial(batch_scan,
        filepaths=files,
        steps=params.steps
    )

    distributions = []
    cntx = mp.get_context('spawn')
    with cntx.Pool(processes=params.n_workers) as pool:
        for batch in tqdm(
            pool.imap_unordered(pfxn, [batches[b] for b in range(Lb)]),
            desc='Scanning frames',
            total=Lb
        ):
            distributions.extend(batch)
    distributions = [d[1] for d in sorted(distributions, key=lambda d: d[0])]

    log.info('Building intensity distribution graph', Lt)
    graph_distributions(distributions, params)
    log.info('Rasterized intensity heatmap saved to %s. Check before selecting multiplier')

    threshold = safe_input('Select a number of standard deviations to remove: ', float)
    log.info('User selected %.3f standard deviations as threshold', threshold)
    return threshold

def remove_background(
    threshold: float,
    params: Params
    ) -> None:


    return
