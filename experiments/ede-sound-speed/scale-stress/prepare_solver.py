"""Reapply the reviewed time-only patch, then extend the scalar Einstein-fluid system."""

from pathlib import Path
import runpy, subprocess, sys, tarfile, hashlib
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent
OLD = runpy.run_path(str(ROOT.parent / "prepare_solver.py"))
SRC = ROOT / ".solver" / OLD["NAME"]
once = OLD["once"]


def patch(src):
    OLD["patch"](src)
    f = src / "fortran/DarkEnergyInterface.f90"
    t = once(
        f.read_text(),
        "        logical :: use_tabulated_w = .false.",
        """        real(dl) :: s_early_hi=0._dl, s_late_hi=0._dl, k_turn=0._dl, shear_eps=0._dl
        logical :: use_tabulated_w = .false.""",
    )
    t = once(
        t,
        "    procedure :: SetwTable",
        """    procedure :: ede_cs2
    procedure :: SetwTable""",
    )
    t = once(
        t,
        "    function TDarkEnergyModel_grho_de(this, a)",
        """    real(dl) function ede_cs2(this,a,k)
    class(TDarkEnergyEqnOfState), intent(in) :: this
    real(dl), intent(in) :: a,k
    real(dl) :: u,low,high
    low=this%cs2_lam
    if (this%cs2_final>=0._dl) then
        u=1._dl/(1._dl+(this%sound_a/a)**this%sound_m)
        low=low+(this%cs2_final-low)*u
        if (this%k_turn>0._dl) then
            high=this%s_early_hi+(this%s_late_hi-this%s_early_hi)*u
            low=low+(high-low)*k**2/(k**2+this%k_turn**2)
        end if
    end if
    ede_cs2=low
    end function ede_cs2

    function TDarkEnergyModel_grho_de(this, a)""",
    )
    f.write_text(t)
    f = src / "camb/dark_energy.py"
    tag = '        ("use_tabulated_w", c_bool,'
    f.write_text(
        once(
            f.read_text(),
            tag,
            "".join(
                f'        ("{name}", c_double),\n'
                for name in ["s_early_hi", "s_late_hi", "k_turn", "shear_eps"]
            )
            + tag,
        )
    )
    f = src / "fortran/DarkEnergyFluid.f90"
    t = f.read_text()
    i = t.index("    real(dl) sound_sq, sound_u")
    j = t.index("    one_plus_w = 1 + w", i)
    t = (
        t[:i]
        + """    real(dl) sound_sq
    sound_sq=this%ede_cs2(a,k)
"""
        + t[j:]
    )
    t = once(
        t,
        "        this%num_perturb_equations = 2\n    end if\n\n    end subroutine TDarkEnergyFluid_Init",
        """        this%num_perturb_equations = 2
        if (this%shear_eps/=0._dl) this%num_perturb_equations = 3
    end if

    end subroutine TDarkEnergyFluid_Init""",
    )
    t = once(
        t,
        "    fluid_scale_independent = this%cs2_lam > 0.99_dl .and. &",
        """    fluid_scale_independent = this%k_turn<=0._dl .and. this%shear_eps==0._dl .and. &
        this%cs2_lam > 0.99_dl .and. &""",
    )
    # Q = (1+w) sigma. The dynamical shear source uses the metric shear computed in derivs.
    tag = "            k*sound_sq*y(w_ix)/one_plus_w"
    t = once(
        t,
        tag,
        tag
        + """
        if (this%shear_eps/=0._dl) ayprime(w_ix+1)=ayprime(w_ix+1)-k*y(w_ix+2)/one_plus_w""",
    )
    f.write_text(t)
    f = src / "fortran/equations.f90"
    t = once(
        f.read_text(),
        "    integer, parameter :: i_max = i_vde",
        "    integer, parameter :: i_max = i_vde + 1",
    )
    tag = "    real(dl) dgrho_de, dgq_de, cs2_de"
    t = once(
        t,
        tag,
        tag
        + """
    real(dl) :: dgpi_x, pidot_x, ede_s, ede_A, ede_Q""",
    )
    tag = "        EV%w_ix, a, adotoa, k, z, ay)"
    t = once(
        t,
        tag,
        tag
        + """

    ! Scale-stress experiment, flat scalar perturbations only.
    dgpi_x=0._dl
    pidot_x=0._dl
    if (.not. EV%is_cosmological_constant) then
        select type (de=>State%CP%DarkEnergy)
        class is (TDarkEnergyEqnOfState)
            if (de%shear_eps/=0._dl) then
                ede_s=de%ede_cs2(a,k)
                ede_A=de%shear_eps*ede_s*(1._dl-ede_s)
                ede_Q=ay(EV%w_ix+2)
                ayprime(EV%w_ix+2)=-3._dl*adotoa*(ede_s-w_dark_energy_t)*ede_Q &
                    -ede_A*(1._dl+w_dark_energy_t)*k*(ay(EV%w_ix+1)+sigma)
                dgpi_x=1.5_dl*grhov_t*ede_Q
                pidot_x=1.5_dl*grhov_t*ayprime(EV%w_ix+2)
            end if
        end select
    end if""",
    )
    t = once(
        t,
        "            dgs = grhog_t*pig + grhor_t*pir",
        "            dgs = grhog_t*pig + grhor_t*pir + dgpi_x",
    )
    # Keep both the Weyl source and its time derivative consistent, including rho' pi.
    tag = "        dgpi = grhor_t*pir + grhog_t*pig"
    t = once(t, tag, tag + " + dgpi_x")
    t = once(
        t,
        "        dgpi_diff = 0 ! sum (3*p_nu -rho_nu)*pi_nu",
        """        dgpi_diff = 0
        if (dgpi_x/=0._dl) dgpi_diff=(3._dl*w_dark_energy_t-1._dl)*dgpi_x""",
    )
    tag = "        pidot_sum = grhog_t*pigdot + grhor_t*pirdot"
    t = once(t, tag, tag + " + pidot_x")
    tag = "                        + etak/EV%Kf(1) - dgpi/k + vbdot)"
    t = once(
        t,
        tag,
        "                        + etak/EV%Kf(1) - (grhor_t*pir+grhog_t*pig+dgpi_x)/k + vbdot)",
    )
    f.write_text(t)


def build():
    SRC.parent.mkdir(exist_ok=True)
    file = SRC.parent / (OLD["NAME"] + ".tar.gz")
    if not file.exists():
        url = "https://files.pythonhosted.org/packages/source/c/camb/" + file.name
        file.write_bytes(urlopen(url, timeout=100).read())
    assert hashlib.sha256(file.read_bytes()).hexdigest() == OLD["SHA"]
    if not SRC.exists():
        with tarfile.open(file) as s:
            s.extractall(SRC.parent, filter="data")
        patch(SRC)
    assert "dgpi_x=1.5_dl" in (SRC / "fortran/equations.f90").read_text()
    subprocess.run([sys.executable, "setup.py", "make"], cwd=SRC, check=True)


if __name__ == "__main__":
    build()
