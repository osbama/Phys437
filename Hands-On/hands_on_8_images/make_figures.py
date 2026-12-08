"""Schematic figures for the DTC hands-on notebook (matplotlib -> PNG + SVG)."""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, FancyArrowPatch, Rectangle, Arc

OUT = os.path.dirname(os.path.abspath(__file__))
os.makedirs(OUT, exist_ok=True)

GREEN, PURPLE, BLUE, ORANGE = "#76B900", "#6F42C1", "#3B82F6", "#F59E0B"
RED, DARK, GRAY, LIGHT = "#DC2626", "#1F2937", "#6B7280", "#E5E7EB"
plt.rcParams.update({"font.family": "DejaVu Sans", "mathtext.fontset": "dejavusans",
                     "svg.fonttype": "path"})


def save(fig, name):
    for ext in ("png", "svg"):
        fig.savefig(os.path.join(OUT, f"{name}.{ext}"), dpi=140, facecolor="white",
                    bbox_inches="tight", pad_inches=0.15)
    plt.close(fig)


def blank(ax, xlim, ylim):
    ax.set_xlim(*xlim); ax.set_ylim(*ylim); ax.axis("off")


def arrow(ax, p0, p1, color=DARK, lw=2.0, ms=14, style="-|>", **kw):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle=style, mutation_scale=ms,
                                 color=color, lw=lw, shrinkA=0, shrinkB=0, **kw))


def box(ax, x, y, w, h, text="", fc="white", ec=DARK, fs=11, tc=DARK, lw=1.6, r=0.08, **kw):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}",
                                fc=fc, ec=ec, lw=lw, **kw))
    if text:
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color=tc)


def spin(ax, x, y, up=True, color=None, L=0.55, lw=2.6, angle=None):
    """Draw a spin arrow centred at (x, y). angle (rad) measured from +z towards +x."""
    if angle is None:
        angle = 0.0 if up else np.pi
    if color is None:
        color = GREEN if np.cos(angle) > 0 else PURPLE
    dx, dy = L * np.sin(angle) / 2, L * np.cos(angle) / 2
    arrow(ax, (x - dx, y - dy), (x + dx, y + dy), color=color, lw=lw, ms=13)


# ----------------------------------------------------------------------------
def fig_space_vs_time():
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.3))
    # --- space crystal
    ax = axes[0]; blank(ax, (0, 10), (0, 6))
    ax.text(5, 5.6, "Ordinary crystal: order in space", ha="center", fontsize=14, weight="bold", color=DARK)
    ax.text(0.2, 4.55, "Laws of physics:", fontsize=10.5, color=GRAY)
    ax.text(0.2, 4.15, "same at every position $x$", fontsize=10.5, color=GRAY)
    ax.add_patch(Rectangle((4.6, 4.05), 5.0, 0.75, fc="#DBEAFE", ec=BLUE, lw=1.2))
    ax.text(7.1, 4.42, "uniform liquid", ha="center", va="center", fontsize=10, color=BLUE)
    arrow(ax, (6.9, 3.85), (6.9, 3.05), color=GRAY, lw=1.6)
    ax.text(7.1, 3.45, "cool down", fontsize=10, color=GRAY, va="center")
    ax.text(0.2, 2.45, "State of matter:", fontsize=10.5, color=GRAY)
    ax.text(0.2, 2.05, "repeats only every $a$", fontsize=10.5, color=GRAY)
    xs = np.linspace(4.5, 9.3, 7)
    for x in xs:
        ax.add_patch(Circle((x, 2.3), 0.22, fc=BLUE, ec="white", lw=1.5))
    ax.annotate("", xy=(xs[1], 1.65), xytext=(xs[0], 1.65),
                arrowprops=dict(arrowstyle="<->", color=DARK, lw=1.4))
    ax.text((xs[0] + xs[1]) / 2, 1.3, "$a$", ha="center", fontsize=12, color=DARK)
    ax.text(5, 0.35, "continuous translation symmetry  $\\to$  discrete ($x \\to x+a$)",
            ha="center", fontsize=10.5, color=DARK)
    # --- time crystal
    ax = axes[1]; blank(ax, (0, 10), (0, 6))
    ax.text(5, 5.6, "Discrete time crystal: order in time", ha="center", fontsize=14, weight="bold", color=DARK)
    ax.text(0.1, 4.55, "Laws of physics (drive):", fontsize=10.5, color=GRAY)
    ax.text(0.1, 4.15, "repeat every period $T$", fontsize=10.5, color=GRAY)
    ts = np.linspace(4.3, 9.5, 7)
    ax.plot([4.0, 9.8], [4.05, 4.05], color=GRAY, lw=1.2)
    for t in ts:
        ax.add_patch(Rectangle((t - 0.1, 4.05), 0.2, 0.7, fc=ORANGE, ec="none"))
    ax.annotate("", xy=(ts[1], 4.95), xytext=(ts[0], 4.95),
                arrowprops=dict(arrowstyle="<->", color=DARK, lw=1.4))
    ax.text((ts[0] + ts[1]) / 2, 5.08, "$T$", ha="center", fontsize=12, color=DARK)
    ax.text(0.1, 2.45, "State of matter:", fontsize=10.5, color=GRAY)
    ax.text(0.1, 2.05, "repeats only every $2T$", fontsize=10.5, color=GRAY)
    for k, t in enumerate(ts):
        spin(ax, t, 2.3, up=(k % 2 == 0), L=1.0)
    ax.annotate("", xy=(ts[2], 1.45), xytext=(ts[0], 1.45),
                arrowprops=dict(arrowstyle="<->", color=DARK, lw=1.4))
    ax.text(ts[1], 1.08, "$2T$", ha="center", fontsize=12, color=DARK)
    arrow(ax, (4.0, 0.85), (9.8, 0.85), color=GRAY, lw=1.2, ms=10)
    ax.text(9.8, 0.55, "time", ha="right", fontsize=10, color=GRAY)
    ax.text(5, 0.05, "discrete time-translation symmetry ($t \\to t+T$)  $\\to$  ($t \\to t+2T$)",
            ha="center", fontsize=10.5, color=DARK)
    save(fig, "dtc_space_vs_time")


# ----------------------------------------------------------------------------
def fig_three_criteria():
    fig, axes = plt.subplots(1, 3, figsize=(13, 3.9))
    t = np.arange(0, 21)
    # 1 subharmonic response
    ax = axes[0]
    ax.set_title("1. Subharmonic response", fontsize=13, weight="bold", color=DARK, loc="left")
    ax.plot(t, 0.8 * (-1) ** t, "-o", color=GREEN, ms=5, lw=1.6)
    for k in t:
        ax.axvline(k, color=ORANGE, lw=0.8, alpha=0.5, zorder=0)
    ax.set_xlabel("time  $t/T$   (orange lines = drive pulses)\n\nsignal period $2T$  $\\Rightarrow$  frequency $\\omega_D/2$", color=DARK, fontsize=10.5)
    ax.set_ylabel(r"$\langle Z_i(t)\rangle$", color=DARK); ax.set_ylim(-1.15, 1.15); ax.set_xlim(-0.5, 12.5)
    # 2 rigidity
    ax = axes[1]
    ax.set_title("2. Rigidity", fontsize=13, weight="bold", color=DARK, loc="left")
    f = np.linspace(0.2, 0.8, 600)
    lor = lambda f0, w=0.006: w ** 2 / ((f - f0) ** 2 + w ** 2)
    for k, (d, a) in enumerate([(0.0, 1.0), (0.05, 0.75), (0.1, 0.5)]):
        ax.plot(f, lor(0.5 - d) * 0.5 + lor(0.5 + d) * 0.5 + 0 * k, color=GRAY, lw=1.4, ls="--", alpha=a)
    ax.plot(f, lor(0.5), color=GREEN, lw=2.4)
    ax.set_xticks([0.4, 0.5, 0.6]); ax.set_xticklabels(["", r"$\omega_D/2$", ""])
    ax.set_yticks([]); ax.set_ylabel("spectrum", color=DARK)
    ax.set_xlabel("frequency\n\nno fine-tuning of the drive needed", color=DARK, fontsize=10.5)
    ax.text(0.21, 0.95, "DTC:\npeak stays put", color="#3F6600", fontsize=10, va="top")
    ax.text(0.79, 0.95, "free spins:\npeak splits", color=GRAY, fontsize=10, va="top", ha="right")
    # 3 persistence
    ax = axes[2]
    ax.set_title("3. Persistence", fontsize=13, weight="bold", color=DARK, loc="left")
    tt = np.linspace(0, 100, 300)
    ax.plot(tt, 0.85 + 0 * tt, color=GREEN, lw=2.4)
    ax.plot(tt, 0.85 * np.exp(-tt / 45), color=ORANGE, lw=2)
    ax.plot(tt, 0.85 * np.exp(-tt / 6), color=RED, lw=2)
    ax.text(98, 0.9, "DTC (many-body localized)", color="#3F6600", fontsize=10, ha="right", va="bottom")
    ax.text(98, 0.42, "prethermal /\nspecial states only", color="#B45309", fontsize=10, ha="right", va="bottom")
    ax.text(12, 0.06, "thermalizing", color=RED, fontsize=10, ha="left", va="bottom")
    ax.set_ylim(0, 1.1); ax.set_xlim(0, 100); ax.set_xticks([]); ax.set_yticks([0, 1])
    ax.set_xlabel("time\n\ngeneric initial states; lifetime grows with size", color=DARK, fontsize=10.5); ax.set_ylabel("oscillation amplitude", color=DARK)
    for ax in axes:
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
    fig.subplots_adjust(wspace=0.32, bottom=0.25)
    save(fig, "dtc_three_criteria")


# ----------------------------------------------------------------------------
def fig_thermal_vs_mbl():
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.6))
    rng = np.random.default_rng(4)
    titles = ["Generic driven chain: heats up, forgets",
              "Disordered chain (MBL): stays local, remembers"]
    for a, ax in enumerate(axes):
        blank(ax, (0, 10), (0, 6.2))
        ax.text(5, 5.85, titles[a], ha="center", fontsize=13, weight="bold", color=DARK)
        pattern = [1, 0, 0, 1, 1, 0, 1, 0]
        xs = np.linspace(2.0, 9.4, 8)
        rows = [("$t = 0$", 4.7), ("$t = 2T$", 3.3), ("$t = 40T$", 1.9)]
        for r, (lab, y) in enumerate(rows):
            ax.text(0.05, y, lab, fontsize=11, color=DARK, va="center")
            for k, x in enumerate(xs):
                if a == 0:
                    ang = (0 if pattern[k] else np.pi) + rng.normal(0, [0, 0.9, 6][r])
                    col = None if r == 0 else (GRAY if r == 2 else None)
                    spin(ax, x, y, angle=ang, L=0.85, color=col)
                else:
                    ang = (0 if pattern[k] else np.pi) + rng.normal(0, [0, 0.18, 0.22][r])
                    spin(ax, x, y, angle=ang, L=0.85)
            if a == 0 and r < 2:
                # wavy "energy spreads" links
                for k in range(7):
                    ax.plot([xs[k] + 0.25, xs[k + 1] - 0.25], [y - 0.62, y - 0.62], color=RED, lw=1.5, alpha=0.6)
            if a == 1 and r < 2:
                for k in range(7):
                    lw = [2.6, 0.5, 1.8, 0.6, 2.9, 1.0, 0.5][k]
                    ax.plot([xs[k] + 0.25, xs[k + 1] - 0.25], [y - 0.62, y - 0.62], color=BLUE, lw=lw, alpha=0.8)
        if a == 0:
            ax.text(5.2, 0.75, "interactions spread energy and entanglement everywhere",
                    ha="center", fontsize=10.5, color=RED)
            ax.text(5, 0.25, "$\\Rightarrow$ featureless 'infinite-temperature' state, $\\langle Z_i\\rangle \\to 0$",
                    ha="center", fontsize=10.5, color=DARK)
        else:
            ax.text(5, 0.75, "random couplings $J_i$ (line thickness) trap excitations",
                    ha="center", fontsize=10.5, color=BLUE)
            ax.text(5, 0.25, "$\\Rightarrow$ the initial bit pattern survives (here shown every $2T$)",
                    ha="center", fontsize=10.5, color=DARK)
    save(fig, "dtc_thermal_vs_mbl")


# ----------------------------------------------------------------------------
def fig_circuit():
    fig, ax = plt.subplots(figsize=(13, 5.6)); blank(ax, (0, 13.4), (-2.4, 5.6))
    n = 5; ys = [4.6 - k for k in range(n)]
    bits = ["1", "0", "0", "1", "0"]
    for k, y in enumerate(ys):
        ax.plot([1.2, 12.0], [y, y], color=DARK, lw=1.2, zorder=0)
        ax.text(1.05, y, f"$|{bits[k]}\\rangle$", ha="right", va="center", fontsize=12, color=DARK)
        ax.text(0.2, y, f"$q_{k}$", ha="center", va="center", fontsize=11, color=GRAY)
    # U1
    for y in ys:
        box(ax, 1.9, y - 0.3, 1.5, 0.6, "$R_x(-\\pi(1{-}\\epsilon))$", fc="#FEF3C7", ec=ORANGE, fs=8.5, r=0.06)
    # U2 even bonds
    def zz(x, k, lab):
        box(ax, x, ys[k + 1] - 0.3, 1.25, 1.6, lab, fc="#DBEAFE", ec=BLUE, fs=10, r=0.06)
    zz(4.2, 0, "$ZZ(J_0)$"); zz(4.2, 2, "$ZZ(J_2)$")
    zz(5.9, 1, "$ZZ(J_1)$"); zz(5.9, 3, "$ZZ(J_3)$")
    # U3
    for k, y in enumerate(ys):
        box(ax, 7.75, y - 0.3, 1.15, 0.6, f"$R_z(2b_{k})$", fc="#EDE9FE", ec=PURPLE, fs=9.5, r=0.06)
    # repeat bracket
    ax.add_patch(Rectangle((1.65, 0.05), 7.5, 5.1, fc="none", ec=GRAY, lw=1.4, ls="--"))
    ax.text(1.65, 5.38, "one Floquet period $U_F$, repeated $t$ times", fontsize=11.5, color=DARK, ha="left", va="center")
    # measurement
    for y in ys:
        box(ax, 10.6, y - 0.3, 0.75, 0.6, "", fc="white", ec=DARK, r=0.05)
        ax.add_patch(Arc((10.975, y - 0.12), 0.42, 0.42, theta1=0, theta2=180, color=DARK, lw=1.2))
        ax.plot([10.975, 11.15], [y - 0.12, y + 0.17], color=DARK, lw=1.2)
    ax.text(10.975, 5.2, "measure $Z$", ha="center", va="center", fontsize=11, color=DARK)
    # labels below
    ax.text(2.65, -0.25, "$U_1$: imperfect\nglobal spin flip", ha="center", va="top", fontsize=10.5, color=ORANGE)
    ax.text(5.68, -0.25, "$U_2$: random Ising couplings\n(even bonds, then odd bonds)", ha="center", va="top", fontsize=10.5, color=BLUE)
    ax.text(8.33, -0.25, "$U_3$: small\nlongitudinal fields", ha="center", va="top", fontsize=10.5, color=PURPLE)
    # decomposition inset
    x0, y0 = 10.0, -1.15
    ax.text(1.3, -1.75, "Gate identity used for every bond:", fontsize=11, color=DARK, va="center")
    bx = 5.3
    box(ax, bx, -2.3, 1.2, 1.1, "$ZZ(J)$", fc="#DBEAFE", ec=BLUE, fs=10, r=0.06)
    for yy in (-1.5, -2.0):
        ax.plot([bx - 0.4, bx + 1.6], [yy, yy], color=DARK, lw=1.2, zorder=0)
        ax.plot([7.6, 12.2], [yy, yy], color=DARK, lw=1.2, zorder=0)
    ax.text(7.1, -1.75, "=", fontsize=16, ha="center", va="center", color=DARK)
    for xc in (8.2, 11.6):
        ax.add_patch(Circle((xc, -1.5), 0.08, fc=DARK, ec=DARK))
        ax.plot([xc, xc], [-1.5, -2.17], color=DARK, lw=1.2)
        ax.add_patch(Circle((xc, -2.0), 0.17, fc="white", ec=DARK, lw=1.2))
        ax.plot([xc - 0.17, xc + 0.17], [-2.0, -2.0], color=DARK, lw=1.2)
        ax.plot([xc, xc], [-2.17, -1.83], color=DARK, lw=1.2)
    box(ax, 9.25, -2.3, 1.3, 0.6, "$R_z(2J)$", fc="#DBEAFE", ec=BLUE, fs=10, r=0.06)
    ax.text(12.35, -1.75, "$= e^{-iJ Z\\otimes Z}$", fontsize=11.5, color=DARK, va="center")
    save(fig, "dtc_floquet_circuit")


# ----------------------------------------------------------------------------
def fig_rigidity_cartoon():
    fig, axes = plt.subplots(2, 1, figsize=(12, 4.4))
    eps = 0.12
    for a, ax in enumerate(axes):
        blank(ax, (-1.6, 13.6), (-1.0, 1.3)); ax.set_aspect("equal")
        nT = 8
        for t in range(nT):
            x = 1.4 * t
            ax.add_patch(Circle((x, 0), 0.55, fc="white", ec=LIGHT, lw=1.5))
            if a == 0:
                ang = np.pi * (1 - eps) * t
            else:
                ang = np.pi * t + 0.18 * (1 if t > 0 else 0) * (-1) ** t
            spin(ax, x, 0, angle=ang, L=0.95)
            ax.text(x, -0.85, f"$t={t}T$" if t else "$t=0$", ha="center", fontsize=9.5, color=GRAY)
        if a == 0:
            ax.text(-1.5, 1.12, "One isolated spin: every flip misses by $\\epsilon\\pi$, and the misses add up",
                    fontsize=12, weight="bold", color=DARK)
            ax.text(13.5, 0.0, "error after $t$ kicks:\n$t\\,\\epsilon\\,\\pi$  $\\Rightarrow$  beats,\nperiod $\\neq 2T$", ha="right", va="center", fontsize=10.5, color=RED)
        else:
            ax.text(-1.5, 1.12, "Same spin inside a disordered Ising chain: neighbours pull it back to $\\pm z$",
                    fontsize=12, weight="bold", color=DARK)
            ax.text(13.5, 0.0, "error stays\nbounded  $\\Rightarrow$\nperiod exactly $2T$", ha="right", va="center", fontsize=10.5, color=GREEN)
    fig.subplots_adjust(hspace=0.25)
    save(fig, "dtc_rigidity_cartoon")


# ----------------------------------------------------------------------------
def fig_pi_pairing():
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.6), gridspec_kw={"width_ratios": [1, 1.25]})
    ax = axes[0]; blank(ax, (-1.75, 1.75), (-1.55, 1.75)); ax.set_aspect("equal")
    ax.text(0, 1.62, "Floquet eigenvalues $e^{-i\\theta}$ on the unit circle", ha="center", fontsize=12, weight="bold", color=DARK)
    ax.add_patch(Circle((0, 0), 1.0, fc="none", ec=GRAY, lw=1.5))
    angs = [0.35, 1.25, 2.3]
    cols = [GREEN, BLUE, ORANGE]
    for a, c in zip(angs, cols):
        p = np.array([np.cos(a), np.sin(a)])
        ax.plot([p[0], -p[0]], [p[1], -p[1]], color=c, lw=1.3, ls="--", alpha=0.8)
        ax.add_patch(Circle(p, 0.07, fc=c, ec="white", lw=1.2, zorder=3))
        ax.add_patch(Circle(-p, 0.07, fc="white", ec=c, lw=2.2, zorder=3))
    p = np.array([np.cos(angs[0]), np.sin(angs[0])])
    ax.text(p[0] + 0.12, p[1] + 0.02, "$|+\\rangle_s$", fontsize=12, color=GREEN, va="center")
    ax.text(-p[0] - 0.12, -p[1] - 0.02, "$|-\\rangle_s$", fontsize=12, color=GREEN, va="center", ha="right")
    ax.text(0.42, -0.3, "partners are\n$\\pi$ apart", ha="center", fontsize=10.5, color=DARK)
    ax.text(0, -1.38, "every eigenstate has a partner exactly opposite", ha="center", fontsize=10.5, color=DARK)

    ax = axes[1]; blank(ax, (0, 10), (0, 6.2))
    ax.text(5, 5.85, "Why $\\pi$-pairing means period doubling", ha="center", fontsize=12, weight="bold", color=DARK)
    ax.text(0.2, 5.0, "Eigenstates are 'cat' pairs built from a bit string $s$ and its flip $\\bar{s}$:", fontsize=10.5, color=DARK)
    ax.text(5, 4.3, "$|\\pm\\rangle_s = \\left(|s\\rangle \\pm |\\bar{s}\\rangle\\right)/\\sqrt{2}$,     "
                    "$U_F|\\pm\\rangle_s = \\pm e^{-i\\theta_s}|\\pm\\rangle_s$", ha="center", fontsize=12, color=DARK)
    ax.text(0.2, 3.5, "A measurable bit string is the sum of the pair:", fontsize=10.5, color=DARK)
    y = 2.55
    def ket(x, pat, c):
        box(ax, x, y - 0.42, 1.9, 0.84, "", fc="white", ec=c, r=0.1)
        for k, u in enumerate(pat):
            spin(ax, x + 0.35 + 0.4 * k, y, up=bool(u), L=0.5, lw=2.0)
    def uf(x):
        arrow(ax, (x, y), (x + 0.6, y), color=DARK, lw=1.6, ms=11)
        ax.text(x + 0.3, y + 0.3, "$U_F$", ha="center", fontsize=10.5, color=DARK)
    ket(0.3, [1, 0, 0, 1], DARK)
    uf(2.3)
    ket(3.0, [0, 1, 1, 0], DARK)
    uf(5.0)
    ket(5.7, [1, 0, 0, 1], DARK)
    uf(7.7)
    ax.text(8.9, y, "$\\cdots$", fontsize=16, ha="center", va="center", color=DARK)
    ax.text(1.25, 1.75, "$|s\\rangle \\propto |+\\rangle+|-\\rangle$", ha="center", fontsize=10.5, color=GRAY)
    ax.text(3.95, 1.75, "$\\propto |+\\rangle-|-\\rangle \\propto |\\bar{s}\\rangle$", ha="center", fontsize=10.5, color=GRAY)
    ax.text(6.65, 1.75, "$\\propto |+\\rangle+|-\\rangle$", ha="center", fontsize=10.5, color=GRAY)
    ax.text(5, 0.75, "The relative sign flips once per period, so the pattern returns only after $2T$.",
            ha="center", fontsize=10.5, color=DARK)
    ax.text(5, 0.2, "This holds for $every$ bit string $s$: 'eigenstate order'.", ha="center", fontsize=10.5, color=DARK)
    save(fig, "dtc_pi_pairing")


# ----------------------------------------------------------------------------
def fig_phase_diagram():
    fig, ax = plt.subplots(figsize=(11.5, 4.0))
    e = np.linspace(0, 0.5, 400)
    ec = 0.2
    order = 1 / (1 + np.exp((e - ec) / 0.035)) * (1 - 0.8 * e)
    var = np.exp(-((e - ec) / 0.05) ** 2)
    ax.axvspan(0, ec - 0.04, color=GREEN, alpha=0.13); ax.axvspan(ec + 0.04, 0.5, color=RED, alpha=0.08)
    ax.axvspan(ec - 0.04, ec + 0.04, color=ORANGE, alpha=0.18)
    ax.plot(e, order, color=GREEN, lw=2.6, label="subharmonic amplitude (order parameter)")
    ax.plot(e, 0.75 * var, color=PURPLE, lw=2.2, ls="--", label="site-to-site fluctuations  Var$(h_i)$")
    ax.text(0.08, 1.12, "DISCRETE TIME CRYSTAL", ha="center", fontsize=11.5, weight="bold", color="#3F6600")
    ax.text(0.08, 1.03, "period $2T$, remembers initial state", ha="center", fontsize=9.5, color=DARK)
    ax.text(0.38, 1.12, "THERMAL", ha="center", fontsize=11.5, weight="bold", color=RED)
    ax.text(0.38, 1.03, "$\\langle Z_i\\rangle \\to 0$, no memory", ha="center", fontsize=9.5, color=DARK)
    ax.text(ec, 0.85, "$\\epsilon_c$", ha="center", fontsize=13, color=DARK)
    ax.set_xlim(0, 0.5); ax.set_ylim(0, 1.22)
    ax.set_xlabel("flip imperfection  $\\epsilon$    (0 = perfect $\\pi$-pulse,   0.5 = $\\pi/2$-pulse)", fontsize=11, color=DARK)
    ax.set_yticks([]); ax.set_xticks([0, 0.5]); ax.set_xticklabels(["0", "0.5"])
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.legend(frameon=False, loc="center right", fontsize=10, bbox_to_anchor=(1.0, 0.5))
    ax.text(0.25, -0.33, "Schematic only: curve shapes and the position of $\\epsilon_c$ depend on the model, system size and noise.",
            ha="center", fontsize=9.5, color=GRAY, style="italic")
    save(fig, "dtc_phase_diagram")


# ----------------------------------------------------------------------------
def fig_workflow():
    fig, ax = plt.subplots(figsize=(13, 3.6)); blank(ax, (0, 13), (0, 3.6))
    steps = [("1  Choose", "random bit string $s$\nrandom couplings $J_i$", "#FEF3C7", ORANGE),
             ("2  Evolve", "apply $U_F^{\\,t}$ for\n$t = 0, 1, \\dots, 50$", "#DBEAFE", BLUE),
             ("3  Measure", "all qubits in $Z$,\nmany shots per $t$", "#EDE9FE", PURPLE),
             ("4  Mitigate", "readout correction,\n$\\epsilon{=}0$ reference run", "#FEE2E2", RED),
             ("5  Analyse", "autocorrelator,\nFourier peak at $\\omega_D/2$", "#ECFCCB", GREEN)]
    w, gap = 2.15, 0.5
    for k, (head, body, fc, ec) in enumerate(steps):
        x = 0.2 + k * (w + gap)
        box(ax, x, 0.9, w, 1.9, "", fc=fc, ec=ec, r=0.12)
        ax.text(x + w / 2, 2.38, head, ha="center", va="center", fontsize=12.5, weight="bold", color=DARK)
        ax.text(x + w / 2, 1.55, body, ha="center", va="center", fontsize=10, color=DARK)
        if k < len(steps) - 1:
            arrow(ax, (x + w + 0.06, 1.85), (x + w + gap - 0.06, 1.85), color=GRAY, lw=2)
    ax.text(6.5, 3.3, "One 'experiment' in this notebook (and in Frey & Rachel's hardware runs)",
            ha="center", fontsize=12.5, weight="bold", color=DARK)
    ax.text(6.5, 0.4, "Repeat for several disorder realizations and several values of the imperfection $\\epsilon$",
            ha="center", fontsize=10.5, color=GRAY)
    save(fig, "dtc_experiment_workflow")


# ----------------------------------------------------------------------------
def fig_mps():
    fig, axes = plt.subplots(1, 2, figsize=(12, 3.5))
    ax = axes[0]; blank(ax, (0, 10), (0, 5))
    ax.text(5, 4.6, "State vector: one big tensor", ha="center", fontsize=12.5, weight="bold", color=DARK)
    box(ax, 1.5, 2.2, 7, 1.2, "$\\psi_{s_0 s_1 \\dots s_{n-1}}$", fc="#FEE2E2", ec=RED, fs=14, r=0.15)
    xs = np.linspace(2.0, 8.0, 9)
    for x in xs:
        ax.plot([x, x], [1.5, 2.2], color=DARK, lw=1.6)
    ax.text(5, 0.85, "$2^n$ complex numbers", ha="center", fontsize=11, color=DARK)
    ax.text(5, 0.3, "$n=57$:  $\\approx 2\\times10^{18}$ bytes  (impossible)", ha="center", fontsize=10.5, color=RED)
    ax = axes[1]; blank(ax, (0, 10), (0, 5))
    ax.text(5, 4.6, "Matrix product state: a chain of small tensors", ha="center", fontsize=12.5, weight="bold", color=DARK)
    for k, x in enumerate(xs):
        if k < len(xs) - 1:
            ax.plot([x, xs[k + 1]], [2.8, 2.8], color=GREEN, lw=3.5, zorder=0)
        ax.plot([x, x], [1.5, 2.8], color=DARK, lw=1.6, zorder=0)
        ax.add_patch(Circle((x, 2.8), 0.27, fc="#ECFCCB", ec=GREEN, lw=1.8))
    ax.annotate("bond dimension $\\chi$", xy=((xs[3] + xs[4]) / 2, 2.85), xytext=(5.0, 3.75), ha="center",
                fontsize=10.5, color="#3F6600", arrowprops=dict(arrowstyle="->", color="#3F6600"))
    ax.text(5, 0.85, "$\\sim n\\,\\chi^2$ numbers;  $\\chi \\sim 2^{S}$ with $S$ the entanglement across a cut",
            ha="center", fontsize=11, color=DARK)
    ax.text(5, 0.3, "little entanglement (localized phase)  $\\Rightarrow$  small $\\chi$  $\\Rightarrow$  57 qubits fit easily",
            ha="center", fontsize=10.5, color="#3F6600")
    save(fig, "dtc_statevector_vs_mps")


# ----------------------------------------------------------------------------
def fig_applications():
    fig, ax = plt.subplots(figsize=(13, 5.6)); blank(ax, (0, 13), (0, 6.0))
    cx, cy = 6.5, 2.6
    box(ax, cx - 1.55, cy - 0.65, 3.1, 1.3, "Discrete time crystal\nrigid, long-lived $2T$ oscillation",
        fc="#ECFCCB", ec=GREEN, fs=10.5, r=0.2, lw=2.2)
    items = [
        (0.2, 3.75, "Benchmarking quantum hardware",
         "a many-qubit, many-cycle signal\nwith a known ideal answer", BLUE, "#DBEAFE"),
        (8.2, 3.75, "AC-field sensing",
         "sharp, interaction-stabilised resonance\nat the subharmonic frequency", ORANGE, "#FEF3C7"),
        (0.2, 0.3, "Protecting entanglement",
         "GHZ 'cat' states live longer inside\nDTC eigenstates", PURPLE, "#EDE9FE"),
        (8.2, 0.3, "Simulating non-equilibrium matter",
         "phase diagrams, MBL transition,\ntopological and 2D time crystals", RED, "#FEE2E2"),
    ]
    for (x, y, head, body, ec, fc) in items:
        w, h = 4.6, 1.3
        box(ax, x, y, w, h, "", fc=fc, ec=ec, r=0.15)
        ax.text(x + w / 2, y + h - 0.33, head, ha="center", va="center", fontsize=11.5, weight="bold", color=DARK)
        ax.text(x + w / 2, y + 0.45, body, ha="center", va="center", fontsize=9.8, color=DARK)
        # connector
        px = x + w if x < cx else x
        py = y + h / 2
        tx = cx - 1.55 if x < cx else cx + 1.55
        ty = cy + (0.3 if y > cy else -0.3)
        ax.plot([px, tx], [py, ty], color=ec, lw=2)
    ax.text(cx, 5.6, "Where could time-crystalline order be useful?", ha="center", fontsize=13, weight="bold", color=DARK)
    save(fig, "dtc_applications")


if __name__ == "__main__":
    fig_space_vs_time(); fig_three_criteria(); fig_thermal_vs_mbl(); fig_circuit()
    fig_rigidity_cartoon(); fig_pi_pairing(); fig_phase_diagram(); fig_workflow()
    fig_mps(); fig_applications()
    print(sorted(os.listdir(OUT)))
