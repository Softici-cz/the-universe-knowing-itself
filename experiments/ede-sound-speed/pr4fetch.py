import concurrent.futures as cf, hashlib, json
from urllib.request import urlopen
from pathlib import Path


def download(job):
    p, repo, sha, rev = job
    target = Path("data") / p.replace("planckpr4lensing/data_pr4/", "").replace(
        "/", "_"
    )

    def ok(b):
        return (
            hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest() == sha
        )

    if target.exists() and ok(target.read_bytes()):
        return
    for v in [rev, "main", rev, "main"]:
        try:
            b = urlopen(
                "https://raw.githubusercontent.com/" + repo + "/" + v + "/" + p,
                timeout=22,
            ).read()
            assert ok(b)
            target.write_bytes(b)
            return
        except Exception as e:
            err = e
    print("FAIL", p, err, flush=True)
    raise RuntimeError(p)


if __name__ == "__main__":
    Path("data").mkdir(exist_ok=True)
    with cf.ThreadPoolExecutor(8) as pool:
        list(pool.map(download, json.load(open("pr4.json"))))
