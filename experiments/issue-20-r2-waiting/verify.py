"""Offline cross-checks for issue 20. Python 3.10+ and the standard library only."""
import argparse
import csv
import hashlib
import io
import json
import math
import statistics
import zipfile
from decimal import Decimal as D, localcontext
from pathlib import Path, PurePosixPath

BASE = Path(__file__).resolve().parent
BUNDLES = {
    "search": "Reprodukce_vyzkumu.zip",
    "stability": "Reprodukce_poruch.zip",
    "applications": "Reprodukce_R2.zip",
}


def require(ok, label):
    if not ok:
        raise ValueError(label)


def manifest(s):
    out = {}
    for line in s.splitlines():
        key, path = line.split("  ", 1)
        p = PurePosixPath(path)
        require(not p.is_absolute() and ".." not in p.parts and "\\" not in path, path)
        require(path == p.as_posix() and path not in out, path)
        out[path] = key
    return out


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def validate():
    listed = manifest((BASE / "SHA256SUMS").read_text(encoding="utf-8"))
    for name, digest in listed.items():
        require(sha((BASE / name).read_bytes()) == digest, name)
    for folder, filename in BUNDLES.items():
        src = BASE / folder / filename
        with zipfile.ZipFile(src) as z:
            hashes = manifest(z.read("SHA256SUMS").decode())
            require(len(z.namelist()) == len(hashes) + 1, filename)
            require(set(z.namelist()) == set(hashes) | {"SHA256SUMS"}, filename)
            for path, digest in hashes.items():
                require(sha(z.read(path)) == digest, path)
            for name, digest in listed.items():
                if name.startswith(folder + "/") and name != folder + "/" + filename:
                    require(hashes[name.split("/", 1)[1]] == digest, name)
            print(folder, "verified", len(hashes), "members plus inner manifest")
    print("Verified", len(listed), "tracked checksums")


def rows(z, path):
    return list(csv.DictReader(io.StringIO(z.read(path).decode("utf-8-sig"))))


def study():
    def read(name):
        return json.loads(z.read(name))
    with zipfile.ZipFile(BASE / "search" / BUNDLES["search"]) as z:
        a = {}
        for i in [1, 2]:
            left = read(f"research/calc{i}/values.json")
            right = read(f"research/check{i}/values.json")
            require(left == right and len(left) == 60, "initial solver disagreement")
            a.update(left)
        require(len(set(a.values())) == 120, "unexpected collision")
        print("Original search", len(a), "distinct results")
    with zipfile.ZipFile(BASE / "stability" / BUNDLES["stability"]) as z:
        def combine(source):
            return read("v2/data/" + source + ".json") | read("v2/data/" + source + "_F.json")
        vals = combine("solve")
        require(vals == combine("check") and len(vals) == 360, "perturbation solvers")
        require(all(len(D(v).as_tuple().digits) == 330 for v in vals.values()), "precision")
        require(read("calibration/gate.json")["decision"] == "PASS", "calibration")
        groups = {}
        with localcontext() as ctx:
            ctx.prec = 30
            for key, x in vals.items():
                if not key.endswith(".0"):
                    continue
                prefix = key[:3]
                A = D(x)
                count = 0
                for n in range(1, 6):
                    B = D(vals[f"{prefix}.{n}"])
                    if A.as_tuple().digits[:30] == B.as_tuple().digits[:30] and +A == +B:
                        count += 1
                groups[prefix] = count
        passed = {k: vals[k+".0"] for k, v in groups.items() if v == 5}
        require(len(groups) == 60 and len(passed) == 30, "six-rule groups")
        require(len(set(passed.values())) == 21, "stable ratios")
        require({k[0] for k in passed} == set("CEF"), "stable families")
        require(all(groups[k] == v["matches"] for k,v in read("v2/data/groups.json").items()), "group counts")
        print("Complete groups", len(passed), "distinct ratios", len(set(passed.values())))
    with zipfile.ZipFile(BASE / "applications" / BUNDLES["applications"]) as z:
        require(passed["F01"] == read("reference/F_targets.json")["F01"], "reference")
        r = read("results/numbers.json")
        require(D(passed["F01"]).quantize(D("1e-26")) == D(r["R"]), "interval calculation")
        print("R2", r["R"])
        rho = 0.75
        ratio = float(r["R"])
        finite = next(v for v in rows(z,"results/finite_bounds.csv") if float(v["alpha"]) == 1e-4)
        scale = rho/(1-rho)
        target = scale * sum(float(finite["residual_end_beta_"+k]) for k in ("lo","hi")) / (2*5)
        v = rows(z,"results/efficiency.csv")
        require(len(v) == 1000 and all(int(t["n"]) == 100000 for t in v), "queue batches")
        errors = {}
        tab = {s["method"]: float(s["rms"]) for s in rows(z,"results/efficiency_summary.csv")}
        for name, key, factor in [("total","S",1),("R2","D",ratio),("point30","D",0.30),
                                 ("missed10","M",ratio),("corrected10","M",float(r["R10"]))]:
            sq = [(scale*float(t[key])/(2*float(t["T"])*factor)/target - 1)**2 for t in v]
            errors[name] = 100*math.sqrt(statistics.fmean(sq))
            require(abs(tab[name] - errors[name]) < 1e-7, name)
            print(f"{name} RMS relative error {errors[name]:.4f}%")
        gain = 100*(1-errors["R2"]/errors["total"])
        require(abs(gain-read("results/paired.json")["reduction_rms"]["value"]) < 1e-7, "gain")
        print(f"Relative reduction {gain:.3f}%")
        clock = [t for t in rows(z,"results/clock.csv") if t["part"] == "test"]
        flags = [(float(t["D"])/float(t["S"]) > float(r["threshold_clock"])) == int(t["maxclock"]) for t in clock]
        require(len(flags) == 1200 and sum(flags) == 1189, "timing")
        print("Timing test",sum(flags),"/",len(flags))
        for seq in ("shapes_rotation","shapes_translation"):
            data = rows(z,"results/"+seq+".csv")
            for sc in ("real","permuted"):
                x = [float(t["diag_ns2"])/float(t["sum_sq_ns2"]) for t in data
                     if t["part"]=="all" and float(t["alpha"])==0.001 and t["scenario"]==sc]
                require(len(x)==12, "replay count")
                mean = statistics.fmean(x)
                report = next(t for t in rows(z,"results/replay_summary.csv")
                              if t["sequence"]==seq and float(t["alpha"])==0.001 and t["scenario"]==sc)
                require(abs(float(report["mean_R"])-mean)<1e-8, "replay")
                print(seq, sc, f"{mean:.6f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--extract", type=Path, help="restore all three projects under a new directory")
    args = parser.parse_args()
    validate()
    study()
    if args.extract:
        args.extract.mkdir(parents=True, exist_ok=False)
        for folder, filename in BUNDLES.items():
            with zipfile.ZipFile(BASE / folder / filename) as z:
                z.extractall(args.extract / folder)
        print("Restored all three packages to", args.extract.resolve())
