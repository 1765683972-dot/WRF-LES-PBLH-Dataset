# MPC-Net: Paired Training and Test Examples

This repository provides six processed WRF-LES example pairs for MPC-Net.
One UTC time instant is included from the training split and one from the test
split. At each time, the YSU, ACM2, and QNSE PBL-scheme inputs share the same
corresponding LES reference field, giving three pairs per split.

## Included examples

| Split | Event ID in the source index | UTC timestamp | PBL schemes | Pairs |
| --- | --- | --- | --- | --- |
| Training | E01 | 2023-11-02 00:00 UTC | YSU, ACM2, QNSE | 3 |
| Test | E41 | 2024-01-21 00:00 UTC | YSU, ACM2, QNSE | 3 |

The event IDs, UTC timestamps, source indices, and input-label paths are recorded
in [pairs.csv](pairs.csv). These examples are intended to demonstrate the data
format and pairing. They are a subset of the complete dataset.

## Directory structure

```text
samples/
  terrain.npy
  train/
    input_YSU.npz
    input_ACM2.npz
    input_QNSE.npz
    label_LES.npz
  test/
    input_YSU.npz
    input_ACM2.npz
    input_QNSE.npz
    label_LES.npz
pairs.csv
schema.json
read_example.py
requirements.txt
SHA256SUMS.txt
```

Each input or label NPZ file contains `volume` and `surface` arrays. Static
terrain is stored once in `samples/terrain.npy` and shared by all six pairs.
Each LES file is also stored once and shared by the three PBL inputs at that time.

## Shapes, channels, and units

The examples retain the lowest **10 source mass levels** on a **186 x 225**
horizontal grid. They are processed low-level fields, rather than full-depth
raw model output.

| Array | Shape | Axis order |
| --- | --- | --- |
| `volume` | `(12, 10, 186, 225)` | channel, vertical level, y, x |
| `surface` | `(3, 186, 225)` | channel, y, x |
| `terrain` | `(2, 186, 225)` | channel, y, x |

The input and label arrays use the same channel ordering:

| Volume channel index | Variable | Physical unit |
| --- | --- | --- |
| 0 | T, air temperature | K |
| 1 | RH, relative humidity | % |
| 2 | Qv, water-vapor mixing ratio | kg/kg |
| 3 | P, full pressure | hPa |
| 4 | u, horizontal wind | m/s |
| 5 | v, horizontal wind | m/s |
| 6 | w, vertical velocity | m/s |
| 7 | TKE, turbulent kinetic energy | m2/s2 |
| 8 | Qc, cloud-water mixing ratio | kg/kg |
| 9 | Qr, rainwater mixing ratio | kg/kg |
| 10 | Qi, cloud-ice mixing ratio | kg/kg |
| 11 | Qs, snow mixing ratio | kg/kg |

Surface channel order is `W10` (m/s), `HFX` (W/m2), and `LH` (W/m2).
Terrain channel order is elevation `H` (m), followed by slope `S` (degrees).
Machine-readable channel descriptions are provided in [schema.json](schema.json).

All published arrays are **float32 in physical units**. The source package uses
fixed-point integers; these examples have already been decoded using the
source channel-specific steps. Do not apply these steps a second time.
The examples have not been Z-score standardized. Source quantization steps are
recorded in `schema.json` for provenance; NPZ compression preserves the exported
float32 values.

## Read a pair

Install the single dependency:

```bash
python -m pip install -r requirements.txt
```

Run the example reader from the repository directory:

```bash
python read_example.py --split train --scheme YSU
python read_example.py --split test --scheme QNSE
```

Or use it from Python:

```python
from read_example import load_pair

x, y = load_pair(split='train', scheme='YSU')
print(x['volume'].shape)   # (12, 10, 186, 225)
print(x['surface'].shape)  # (3, 186, 225)
print(x['terrain'].shape)  # (2, 186, 225)
print(y['volume'].shape)   # (12, 10, 186, 225)
```

The supported splits are `train` and `test`. Supported PBL schemes are `YSU`,
`ACM2`, and `QNSE`. SHA-256 checksums for the package files are listed in
`SHA256SUMS.txt`.

## Access to the complete dataset

To request access to the complete dataset, please contact the corresponding
author listed in the MPC-Net paper.

## Earlier NetCDF example

If the existing repository's top-level `WRF/` and `LES/` directories are retained,
they belong to the earlier single-time NetCDF example. Use the new `samples/`
directories and `read_example.py` together for the processed pairs described here.
