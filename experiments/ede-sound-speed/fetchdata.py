"""Public Planck Plik lite 2018 and DESI BAO DR2 data. Check against Git hashes."""

import concurrent.futures, json, hashlib
from pathlib import Path
from urllib.request import urlopen
from time import sleep


def fetch(item):
    path, remote, sha, commit = item
    target = Path("data") / path.split("/")[-1]

    def check(raw):
        return (
            sha
            == hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
        )

    if target.exists() and check(target.read_bytes()):
        return
    for v in [commit, "master", "main", commit]:
        try:
            url = f"https://raw.githubusercontent.com/{remote}/{v}/{path}"
            data = urlopen(url, timeout=22).read()
            if not check(data):
                raise ValueError(f"Checksum failed {path}")
            target.write_bytes(data)
            print(target, len(data))
            return
        except Exception as e:
            print(v, path, e)
            sleep(1)
    raise RuntimeError(path)


def download():
    Path("data").mkdir(exist_ok=True)
    jobs = json.loads(Path("manifest.json").read_text())
    with concurrent.futures.ThreadPoolExecutor(5) as pool:
        list(pool.map(fetch, jobs))


if __name__ == "__main__":
    download()
