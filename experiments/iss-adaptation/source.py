"""Fetch the two pinned OSD-530 group-mean workbooks. Never fetch subject data."""
import hashlib
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

import numpy as np
from openpyxl import load_workbook

DATA = Path(__file__).resolve().parent / "data"
ROOT = "https://osdr.nasa.gov/geode-py/ws/studies/OSD-530/download"
NAME = "GLDS-530_rna-seq_TGB_050_1_2_64samples_{}group_totalcount_all0removed_scalingnormalized_SEM.xlsx"
SHA256 = {
    11: "acd8f3631bb39ead7517c9e0cd46fd96b46cb5fea19b3c9c3288c46d7907b3b3",
    9: "20f334697fdb33362acdc3c2d4e094a341e7dd9992911fb1a9d840ecf3391489",
}
GROUPS = {
    "mt": "MT-ND1 MT-ND2 MT-CO1 MT-CO2 MT-ATP8 MT-ATP6 MT-CO3 MT-ND3 MT-ND4L MT-ND4 MT-ND5 MT-ND6 MT-CYB".split(),
    "mucin": ["MUC4", "MUC16"],
    "VDR": ["KANK2", "MN1", "RXRA", "TRIM24"],
}
GENES = sum(GROUPS.values(), [])
INDICES = [np.array([GENES.index(g) for g in genes]) for genes in GROUPS.values()]


def workbook(n, download):
    path = DATA / f"{n}.xlsx"
    if not path.exists():
        if not download:
            raise FileNotFoundError(f"{path} missing. Re-run with --download.")
        params = urlencode({"file": NAME.format(n), "source": "datamanager"})
        with urlopen(f"{ROOT}?{params}", timeout=90) as response:
            payload = response.read()
        if hashlib.sha256(payload).hexdigest() != SHA256[n]:
            raise ValueError(f"{n}-group download differs from the pinned release")
        DATA.mkdir(exist_ok=True)
        with path.open("xb") as f:
            f.write(payload)
    if hashlib.sha256(path.read_bytes()).hexdigest() != SHA256[n]:
        raise ValueError(f"Check the release and checksum of {path}")
    return path


def parse(n, download=False, background=False):
    """Read preflight and flight summaries for panels or all remaining features."""
    wb = load_workbook(workbook(n, download), data_only=True, read_only=True)
    try:
        table = wb.active
        # The 11-group file has a misleading, truncated '9grou...' sheet title.
        pre = ["Pre1", "Pre2", "Pre3"] if n == 11 else ["Pre"]
        visits = pre + [f"{s}{j}" for s in ("Flight", "Post") for j in range(1, 5)]
        columns = ["Feature ID"] + [f"{v} - Normalized {kind}" for v in visits
                                    for kind in ("means", "SEM_by_Excel")]
        rows = table.values
        if list(next(rows)) != columns:
            raise ValueError("Unexpected visit labels or column order")
        selected = {}
        other = {}
        if background and n != 11:
            raise ValueError("Only the 11-group workbook supports this check")
        for row in rows:
            gene = row[0]
            if gene in GENES:
                if gene in selected:
                    raise ValueError(f"Ambiguous gene ID {gene}")
                selected[gene] = row[1:1+2*(len(pre)+4)]
            elif background:
                if not gene or gene in other:
                    raise ValueError("Expected distinct nonempty feature IDs")
                other[gene] = row[1:15:2]
        if background:
            matrix = np.array(list(other.values()), dtype=float)
            if set(selected) != set(GENES) or not np.isfinite(matrix).all() or np.any(matrix < 0):
                raise ValueError("Unexpected background or panel membership")
            return matrix
        missing = set(GENES).difference(selected)
        if missing:
            raise ValueError(f"Incomplete panel, stop before scoring: {sorted(missing)}")
        a = np.array([selected[g] for g in GENES], dtype=float)
        if not np.isfinite(a).all() or np.any(a < 0):
            raise ValueError("Missing or negative mean or SEM")
        return a[:, ::2], a[:, 1::2]
    finally:
        wb.close()


def load(download=False):
    means, sem = parse(11, download)
    pooled, sem9 = parse(9, download)
    for x, y in ((means, pooled), (sem, sem9)):
        if not np.allclose(x[:, -4:], y[:, -4:], rtol=1e-8, atol=1e-8):
            raise ValueError("In-flight summary columns disagree across workbooks")
    if not np.allclose(means[:, :3] @ np.array([6, 5, 6]) / 17, pooled[:, 0],
                       rtol=1e-8, atol=1e-8):
        raise ValueError("Pooled baseline disagrees with 6:5:6 weighting")
    return means, sem, pooled[:, 0]
