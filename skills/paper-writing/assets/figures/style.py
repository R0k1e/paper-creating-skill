"""Plots in the style of the diagrams: `from style import C, COLUMN, PAGE, tidy, save`.

Colours and typeface are read from style.tex beside this file, so both kinds of figure change together."""
import pathlib
import re

import matplotlib
import matplotlib.font_manager as fm

matplotlib.use("pdf")
import matplotlib.pyplot as plt

_tex = (pathlib.Path(__file__).parent / "style.tex").read_text(encoding="utf-8")
C = {name: f"#{value}" for name, value in re.findall(r"\\definecolor\{(\w+)\}\{HTML\}\{(\w{6})\}", _tex)}
COLUMN, PAGE = (float(re.search(rf"\\newcommand{{\\{n}}}{{([\d.]+)}}", _tex)[1]) / 2.54 for n in ("columnw", "pagew"))
_font = re.search(r"\\newcommand\{\\figurefont\}\{([^}]+)\}", _tex)[1]
for folder in ("~/Library/Fonts", "~/.fonts", "~/.local/share/fonts"):
    for file in pathlib.Path(folder).expanduser().rglob(f"{_font.replace(' ', '')}*.[to]tf"):
        fm.fontManager.addfont(str(file))
_known = {f.name for f in fm.fontManager.ttflist}
plt.rcParams.update({
    "font.family": [f for f in (_font, "TeX Gyre Heros", "Helvetica", "Arial", "DejaVu Sans") if f in _known], "font.size": 8, "axes.titlesize": 8, "legend.fontsize": 8,
    "pdf.fonttype": 42, "text.color": C["ink"], "axes.labelcolor": C["quiet"], "axes.edgecolor": C["rule"],
    "axes.linewidth": 0.6, "xtick.color": C["rule"], "ytick.color": C["rule"], "xtick.labelcolor": C["ink"],
    "ytick.labelcolor": C["ink"], "legend.frameon": False, "lines.linewidth": 1.4,
})


def tidy(ax, grid="y"):
    ax.spines[["top", "right"]].set_visible(False)
    if grid:
        ax.grid(axis=grid, color=C["panel"], lw=0.8)
        ax.set_axisbelow(True)


def save(fig, path):
    """Save at the size the figure was made, so that it is included without scaling."""
    fig.tight_layout(pad=0.2)
    fig.savefig(path)
    plt.close(fig)
