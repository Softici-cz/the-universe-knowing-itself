"""Planck 2018 SimAll low-E score for the fixed profiles. See Cobaya's planck_2018_lowl.EE."""

from functools import lru_cache
import hashlib, zipfile, numpy as np
from pathlib import Path
from urllib.request import urlopen


@lru_cache(None)
def table():
    file = Path("data/simall.zip")
    if not file.exists():
        url = "https://github.com/CobayaSampler/planck_native_data/releases/download/v1/planck_2018_lowE.zip"
        file.write_bytes(urlopen(url, timeout=100).read())
    assert (
        hashlib.sha256(file.read_bytes()).hexdigest()
        == "7537a97805952b862198b4319bf2dbc286200b945631f96583f254fd42a4183c"
    )
    with zipfile.ZipFile(file) as z, z.open("prob_table.txt") as f:
        prob = np.loadtxt(f)
    assert prob.shape == (3000, 28)
    return prob


def score(dl_ee, cal):
    i = np.floor(dl_ee[2:30] / (cal**2 * 0.0001)).astype(int)
    if i.min() < 0 or i.max() >= 3000:
        return np.inf
    return -2 * table()[i, np.arange(28)].sum()


if __name__ == "__main__":
    print(table().shape)
