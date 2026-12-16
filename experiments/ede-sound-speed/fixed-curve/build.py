"""Private CLASS 3.4.5.0 build. Its fluid inputs are specific to this experiment."""

from pathlib import Path
import tarfile, sys, subprocess, hashlib, os
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent
SRC = ROOT / ".src" / "classy-3.4.5.0"
LIB = SRC.parent / "install"
URL = "https://files.pythonhosted.org/packages/a8/f0/b4954fb77644497b07e7d01799d2f296060a2e4d0bd0bda5d4d0eb40450d/classy-3.4.5.0.tar.gz"
SHA = "f971a2c85f769acd18f637ac12636fe18244563fa8a9d769838981ddd08babda"


def change(s, b, e, n=1):
    assert s.count(b) == n, (b, s.count(b))
    return s.replace(b, e)


def patch():
    b = SRC / "source/background.c"
    s = b.read_text()
    i = s.index("  double Omega_ede = 0.;", s.index("int background_w_fld("))
    j = s.index("  return _SUCCESS_;", i)
    s = (
        s[:i]
        + """  /* Fixed X only. w0_fld is w_final and wa_fld is a_t. */
  const double n=4.2, b=pow(pba->wa_fld,n), d=pow(a,n), S=d/(b+d);
  const double W=(1.+pba->w0_fld)*S;
  *w_fld=W-1.;
  *dw_over_da_fld=(a>0.) ? n*W*(1.-S)/a : 0.;
  *integral_fld=3.*(1.+pba->w0_fld)/n*log((1.+b)/(b+d));

"""
        + s[j:]
    )
    b.write_text(s)
    f = SRC / "source/perturbations.c"
    s = f.read_text()
    tag = '#include "parallel.h"'
    s = change(
        s,
        tag,
        tag
        + """

/* No 1 + (-1 + tiny) subtraction anywhere in the X equations. */
static inline double fixed_x_S(struct background *pba, double a) {
    return a>0. ? 1./(1.+pow(pba->wa_fld/a,4.2)) : 0.;
}
static inline double fixed_x_W(struct background *pba, double a) {
    return (1.+pba->w0_fld)*fixed_x_S(pba,a);
}
static inline double fixed_x_s(struct background *pba, double a) {
    return 0.444+(pba->cs2_fld-0.444)*(1.-fixed_x_S(pba,a));
}
static inline double fixed_x_ca(struct background *pba, double a) {
    return fixed_x_W(pba,a)-1.-1.4*(1.-fixed_x_S(pba,a));
}
""",
    )
    s = change(
        s,
        "(w_fld_ini +1.0)*(w_fld_0+1.0) <= 0.0",
        "pba->w0_fld<=-1. || pba->wa_fld<=0. || pba->cs2_fld<0. || pba->cs2_fld>1.",
    )
    i = s.index("          ppw->pv->y[ppw->pv->index_pt_delta_fld] = - ktau")
    j = s.index(
        "\n", s.index("          ppw->pv->y[ppw->pv->index_pt_theta_fld] = - k*ktau", i)
    )
    s = (
        s[:i]
        + """          const double sx=fixed_x_s(pba,a);
          const double Dx=4.-6.*w_fld+3.*sx+2.*4.2*(1.-fixed_x_S(pba,a));
          ppw->pv->y[ppw->pv->index_pt_delta_fld] = -ktau_two/4.*fixed_x_W(pba,a)*(4.-3.*sx)/Dx*ppr->curvature_ini*s2_squared;
          ppw->pv->y[ppw->pv->index_pt_theta_fld] = -k*ktau_three/4.*sx/Dx*ppr->curvature_ini*s2_squared;"""
        + s[j:]
    )
    s = change(
        s,
        "ca2_fld = w_fld - w_prime_fld / 3. / (1.+w_fld) / a_prime_over_a;",
        "ca2_fld = fixed_x_ca(pba,a);",
    )
    s = change(
        s,
        "ca2 = w_fld - w_prime_fld / 3. / (1.+w_fld) / a_prime_over_a;",
        "ca2 = fixed_x_ca(pba,a);",
    )
    s = change(s, "cs2 = pba->cs2_fld;", "cs2 = fixed_x_s(pba,a);")
    s = change(
        s,
        "pba->cs2_fld * ppw->delta_rho_fld + (pba->cs2_fld-ca2_fld)",
        "fixed_x_s(pba,a) * ppw->delta_rho_fld + (fixed_x_s(pba,a)-ca2_fld)",
    )
    s = s.replace("(1.+w_fld)", "fixed_x_W(pba,a)").replace(
        "(1+w_fld)", "fixed_x_W(pba,a)"
    )
    f.write_text(s)
    f = SRC / "setup.py"
    f.write_text(
        change(
            f.read_text(), '["make","libclass.a","-j"]', '["make","libclass.a","-j5"]'
        )
    )


def build():
    SRC.parent.mkdir(exist_ok=True)
    file = SRC.parent / "source.tar.gz"
    if not file.exists():
        file.write_bytes(urlopen(URL, timeout=100).read())
    assert hashlib.sha256(file.read_bytes()).hexdigest() == SHA
    with tarfile.open(file) as s:
        s.extractall(SRC.parent, filter="data")
    patch()
    subprocess.run(
        [sys.executable, "setup.py", "build", "--build-lib", str(LIB)],
        cwd=SRC,
        check=True,
        env={
            **os.environ,
            "CC": "gcc",
            "CXX": "g++",
            "LDSHARED": "gcc -shared",
            "LDCXXSHARED": "g++ -shared",
            "CCFLAG": "-fPIC",
            "LDFLAG": "-fPIC",
        },
    )
    assert list((LIB / "classy").glob("classy_auto*.so"))


if __name__ == "__main__":
    build()
