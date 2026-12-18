"""Open-boundary estimates, computed without periodic-orbit data."""
from decimal import Decimal
from subprocess import check_output

if not __debug__:
    raise RuntimeError("Run with Python assertions enabled")

for boundary in ["1.047197551196598", "0.84"]:
    for h in (6, 7, 8, 9):
        weights = check_output(["./vol", "open", str(h), boundary])
        result = check_output(["./pencil", "0.5"], input=weights).decode().splitlines()
        print(boundary, h, result[-1], flush=True)
        if h >= 8:
            value = Decimal(result[-1].split()[-1])
            assert value.quantize(Decimal("1e-26")) == Decimal("1.85778317566894661409216933")
