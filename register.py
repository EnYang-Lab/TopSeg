import logging

import suite2p as s2p

from pathlib import Path
from .params import Params, params


log = logging.getLogger(__name__)
default_ops = s2p.run_s2p.default_ops()


def register(
    params: Params = params,
    s2p_opts: dict = {}
    ) -> None:

    if params.skip_registration:
        log.info('Skipping registration')
        return

    opts = s2p.run_s2p.default_opts()
    opts.update(s2p_opts)

    opts['roidetect']   = False
    opts['spikedetect'] = False

    log.info('Registering frames')
    s2p.run_s2p.run_s2p(ops=opts, db={})
    log.info('Completed registration')
    return

