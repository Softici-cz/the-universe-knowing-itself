"""Refresh the self-contained Czech page from the verified study outputs."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent/"calibration"
PAGE = HERE/"pamet-cs.html"
START = '<script id="data" type="application/json">'


def payload():
    trials = json.loads((HERE/"trials.json").read_text())["data"]
    certs = json.loads((HERE/"general.json").read_text())
    # Use the same candidate counts in all families, all probabilities unrounded.
    models = {name: {n: {m: [v["posterior"], v["posterior_se"]]
                          for m, v in run["results"].items() if int(m) <= 256}
                     for n, run in series.items()} for name, series in trials.items()}
    guarantee = {}
    for c in certs:
        if c["hidden_ratio"] == "0":
            guarantee.setdefault(c["n"], {})[c["k"]] = c["retained"]
    return {"models": models, "guarantee": guarantee}


def refresh(page):
    before, body = page.split(START)
    _, after = body.split("</script>", 1)
    data = json.dumps(payload(), separators=(",", ":"), allow_nan=False)
    return before+START+data.replace("<", r"\u003c")+"</script>"+after


if __name__ == "__main__":
    PAGE.write_text(refresh(PAGE.read_text(encoding="utf-8")), encoding="utf-8")
