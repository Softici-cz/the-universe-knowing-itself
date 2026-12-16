"""Install a local CAMB 2.0.5 source tree and add a time-dependent rest-frame cs^2.
The unmodified upstream release, license and data remain in the private build tree.
"""

import hashlib
from pathlib import Path
import subprocess
import sys
import tarfile
import urllib.request

SHA = "9faae0e22d35f7b9e8cd93364ea238681a86e643bc68deb720a3745680e515a5"
NAME = "camb-2.0.5"
ROOT = Path(__file__).resolve().parent
SRC = ROOT / ".solver" / NAME


def once(txt, key, val):
    assert txt.count(key) == 1, key
    return txt.replace(key, val)


def patch(src):
    f = src / "fortran" / "DarkEnergyFluid.f90"
    p = src / "camb" / "dark_energy.py"
    # Put the fields before the two Fortran-only cubic splines of the parent class.
    iface = src / "fortran" / "DarkEnergyInterface.f90"
    anchor = "        logical :: use_tabulated_w = .false."
    iface.write_text(
        once(
            iface.read_text(),
            anchor,
            """        ! EDE experiment, a negative endpoint disables the extension.
        real(dl) :: cs2_final = -1._dl, sound_a = 1._dl, sound_m = 1._dl
"""
            + anchor,
        )
    )
    code = f.read_text()
    if "sound_u" in code:
        raise RuntimeError("Patch must start from a clean CAMB source tree")
    code = once(
        code,
        "    contains\n    procedure :: ReadParams => TDarkEnergyFluid_ReadParams",
        """
    contains
    procedure :: assume_scale_indep_lowz_growth => fluid_scale_independent
    procedure :: ReadParams => TDarkEnergyFluid_ReadParams""",
    )
    start = code.index("    subroutine TDarkEnergyFluid_PerturbationEvolve(")
    end = code.index("    end subroutine TDarkEnergyFluid_PerturbationEvolve", start)
    body = code[start:end]
    assert body.count("this%cs2_lam") == 3
    body = body.replace("this%cs2_lam", "sound_sq")
    body = once(
        body,
        "    one_plus_w = 1 + w",
        """    real(dl) sound_sq, sound_u
    sound_sq = this%cs2_lam
    if (this%cs2_final >= 0._dl .and. this%cs2_final /= this%cs2_lam) then
        sound_u = 1._dl / (1._dl + (this%sound_a / a)**this%sound_m)
        sound_sq = sound_sq + (this%cs2_final - sound_sq) * sound_u
    end if
    one_plus_w = 1 + w""",
    )
    code = (
        code[:start]
        + """
    logical function fluid_scale_independent(this)
    class(TDarkEnergyFluid) :: this
    fluid_scale_independent = this%cs2_lam > 0.99_dl .and. &
        (this%cs2_final < 0._dl .or. this%cs2_final > 0.99_dl)
    end function fluid_scale_independent

"""
        + body
        + code[end:]
    )
    f.write_text(code)
    anchor = '        ("use_tabulated_w", c_bool,'
    p.write_text(
        once(
            p.read_text(),
            anchor,
            """
        ("cs2_final", c_double),
        ("sound_a", c_double),
        ("sound_m", c_double),
"""
            + anchor,
        )
    )


def build():
    builddir = SRC.parent
    builddir.mkdir(exist_ok=True)
    file = builddir / (NAME + ".tar.gz")
    if not file.exists():
        url = "https://files.pythonhosted.org/packages/source/c/camb/" + file.name
        with urllib.request.urlopen(url, timeout=60) as response:
            file.write_bytes(response.read())
    if hashlib.sha256(file.read_bytes()).hexdigest() != SHA:
        raise ValueError("Unexpected CAMB archive")
    if not SRC.exists():
        with tarfile.open(file) as s:
            s.extractall(builddir, filter="data")
        patch(SRC)
    if (
        "real(dl) :: cs2_final"
        not in (SRC / "fortran/DarkEnergyInterface.f90").read_text()
    ):
        raise RuntimeError("Existing source directory has no sound-speed patch")
    subprocess.run([sys.executable, "setup.py", "make"], cwd=SRC, check=True)


if __name__ == "__main__":
    build()
