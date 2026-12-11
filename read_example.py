"""Load one published WRF/LES example pair in physical float32 units."""
import argparse
from pathlib import Path
import numpy as np


def load_pair(split='train', scheme='YSU', root=None):
    if split not in ('train', 'test'):
        raise ValueError('split must be train or test')
    if scheme not in ('YSU', 'ACM2', 'QNSE'):
        raise ValueError('scheme must be YSU, ACM2, or QNSE')
    root = Path(root) if root is not None else Path(__file__).resolve().parent
    with np.load(root / 'samples' / split / f'input_{scheme}.npz', allow_pickle=False) as f:
        x = {key: f[key] for key in f.files}
    with np.load(root / 'samples' / split / 'label_LES.npz', allow_pickle=False) as f:
        y = {key: f[key] for key in f.files}
    x['terrain'] = np.load(root / 'samples/terrain.npy', allow_pickle=False)
    return x, y


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--split', choices=['train', 'test'], default='train')
    p.add_argument('--scheme', choices=['YSU', 'ACM2', 'QNSE'], default='YSU')
    args = p.parse_args()
    x, y = load_pair(args.split, args.scheme)
    print('Inputs:', {k: (a.shape, str(a.dtype)) for k, a in x.items()})
    print('Labels:', {k: (a.shape, str(a.dtype)) for k, a in y.items()})
