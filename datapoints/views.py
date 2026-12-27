"""Charts shared by every edition."""

from datetime import date, timedelta

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap

# Bayes Impact figures: blue first, gold second, grey for what the source does not say. Never a color alone.
BLUE, BLUE_DEEP, BLUE_SOFT, GOLD, GOLD_DEEP, GREY = "#2456a6", "#173a73", "#86a6de", "#9a6f24", "#6b4b12", "#c9c4bb"
GOLD_TO_BLUE = LinearSegmentedColormap.from_list("gold_to_blue", [GOLD, "#ffffff", BLUE])


def use_style() -> None:
    plt.rcParams.update({
        "axes.spines.top": False, "axes.spines.right": False, "axes.titlelocation": "left",
        "figure.figsize": (9, 4), "figure.dpi": 110, "svg.hashsalt": "datapoints",
    })


def bars(series, title: str, color: str = BLUE, unit: str = " %", size=None):
    """Horizontal bars, labelled, first row on top."""
    figure, axis = plt.subplots(figsize=size)
    drawn = axis.barh([str(label) for label in series.index], series, color=color)
    axis.bar_label(drawn, fmt=lambda value: f"{value:g}{unit}", padding=4)
    axis.invert_yaxis()
    axis.set(title=title, xticks=[])
    axis.spines["bottom"].set_visible(False)
    return figure


def columns(series, title: str, highlight=None, unit: str = ""):
    """Vertical bars in time order. `highlight` marks the ones to notice, in gold."""
    figure, axis = plt.subplots()
    marked = [False] * len(series) if highlight is None else highlight
    drawn = axis.bar([str(label) for label in series.index], series, color=[GOLD if m else BLUE for m in marked])
    if unit:
        axis.bar_label(drawn, fmt=lambda value: f"{value:g}{unit}", padding=3)
        axis.set_yticks([])
        axis.spines["left"].set_visible(False)
    axis.set_title(title)
    return figure


def stacked(table, colors: list[str], title: str):
    """Horizontal stacked bars, one color per column, first row on top."""
    figure, axis = plt.subplots()
    table.plot.barh(stacked=True, color=colors, title=title, ax=axis)
    axis.invert_yaxis()
    axis.set_ylabel("")
    axis.legend(frameon=False)
    return figure


def seasons(table, title: str = ""):
    """One small area chart per column, over time."""
    rows = (table.shape[1] + 1) // 2
    figure, axes = plt.subplots(rows, 2, figsize=(10, 2.6 * rows), sharex=True, squeeze=False)
    for axis, name in zip(axes.flat, table):
        axis.plot(table[name], color=BLUE)
        axis.fill_between(table.index, table[name], color=BLUE, alpha=0.15)
        axis.set_title(name)
        axis.set_ylim(0)
    for axis in axes.flat[table.shape[1]:]:
        axis.set_visible(False)
    figure.suptitle(title)
    figure.autofmt_xdate()
    figure.tight_layout()
    return figure


def heatmap(index, title: str, label: str):
    """Places in rows, topics in columns, 1 in the middle of the scale."""
    figure, axis = plt.subplots(figsize=(11, 7))
    image = axis.imshow(index, cmap=GOLD_TO_BLUE, vmin=0, vmax=2, aspect="auto")
    axis.set_xticks(range(index.shape[1]), index.columns, rotation=45, ha="right")
    axis.set_yticks(range(len(index)), index.index)
    figure.colorbar(image, label=label, shrink=0.6)
    axis.set_title(title)
    return figure


def hundred_dots(values, edges: list[float], names: list[str], late: float, title: str, note: str, unit: str = "days"):
    """A hundred dots in columns: each one stands for a hundredth of `values`.

    `edges` cuts the columns, which can cover wider and wider ranges. Dots from `late` on are filled.
    Shares are rounded down, then the largest remainders get the missing dots, so they add up to 100.
    """
    column = np.searchsorted(edges, values, side="right")
    shares = 100 * np.bincount(column, minlength=len(edges) + 1) / len(values)
    dots = shares.astype(int)
    for k in np.argsort(dots - shares, kind="stable")[: 100 - dots.sum()]:
        dots[k] += 1
    figure, axis = plt.subplots(figsize=(11, 4.6))
    for k, count in enumerate(dots):
        filled = k > list(edges).index(late)
        x, y = [k + 0.24 * (d % 2) - 0.12 for d in range(count)], [d // 2 for d in range(count)]
        axis.scatter(x, y, s=90, facecolor=BLUE if filled else "white", edgecolor=BLUE, linewidth=2)
        axis.annotate(str(count), (k, (count - 1) // 2), (0, 12), textcoords="offset points", ha="center",
                      bbox={"facecolor": "white", "edgecolor": "none", "pad": 1.5}, zorder=5)
    middle = np.quantile(values, 0.5, method="lower")
    k = int(np.searchsorted(edges, middle, side="right"))
    low, high = edges[k - 1], edges[k]
    place = k - 0.5 + np.log(middle / low) / np.log(high / low)
    axis.axvline(place, color="black", linewidth=1.5)
    top = (dots.max() + 1) // 2 + 1.2
    axis.text(place - 0.08, top - 0.6, f"{middle:.0f} {unit}", ha="right", va="center", fontweight="bold")
    axis.spines["left"].set_visible(False)
    axis.set(title=title, xticks=range(len(names)), xticklabels=names, yticks=[], ylim=(-0.7, top))
    axis.set_xlabel(note, loc="left")
    return figure


def flow(table, title: str, colors: dict[str, str], unit: str):
    """One ribbon per row, from the whole to its outcome.

    `table` has three columns: a label, its outcome and a count. Rows of the same outcome follow each other.
    """
    label, outcome, count = table.columns
    total = table[count].sum()
    ends = list(dict.fromkeys(table[outcome]))
    gap, step = 0.03 * total, np.linspace(0, 1, 60)
    ease = step * step * (3 - 2 * step)
    figure, axis = plt.subplots(figsize=(11, 6.5))
    axis.plot([0, 0], [0, total], color="black", linewidth=2)
    axis.text(-0.03, total / 2, f"{total}\n{unit}", ha="right", va="center")
    start = 0.0
    middle = -gap * (len(table) - 1) / 2
    end = -2 * gap * (len(ends) - 1) / 2
    for name in ends:
        rows, top = table[table[outcome] == name], end
        for row in rows.itertuples(index=False):
            size = row[2]
            for x, here, there in ((0, start, middle), (1, middle, end)):
                low = here + (there - here) * ease
                axis.fill_between(x + step, low, low + size, color=colors[name], alpha=0.45, linewidth=0)
            axis.text(1, middle + size / 2, f"{100 * size / total:.0f} %  {row[0]}", ha="center", va="center", fontsize=9)
            start, middle, end = start + size, middle + size + gap, end + size
        axis.plot([2, 2], [top, end], color=colors[name], linewidth=4)
        axis.text(2.04, (top + end) / 2, f"{100 * rows[count].sum() / total:.0f} %  {name}", va="center")
        end += 2 * gap
    axis.invert_yaxis()
    axis.set(title=title, xlim=(-0.3, 3))
    axis.axis("off")
    return figure


def calendar(first: date, last: date, title: str, labels: tuple[str, str], months: list[str]):
    """One dot per day, month by month. The first and the last day are larger, in gold and named."""
    shown = [(first.year + (first.month - 1 + k) // 12, (first.month - 1 + k) % 12 + 1)
             for k in range((last.year - first.year) * 12 + last.month - first.month + 1)]
    figure, axes = plt.subplots(1, len(shown), figsize=(2.7 * len(shown), 3), squeeze=False)
    for axis, (year, month) in zip(axes.flat, shown):
        day, offset = date(year, month, 1), date(year, month, 1).weekday()
        while day.month == month:
            column, row = (day.day - 1 + offset) % 7, (day.day - 1 + offset) // 7
            edge = day in (first, last)
            inside = first <= day <= last
            axis.scatter(column, row, s=150 if edge else 80 if inside else 8, color=GOLD if edge else BLUE if inside else GREY)
            day += timedelta(days=1)
        axis.set(title=months[month - 1], xlim=(-0.8, 6.8), ylim=(6.6, -0.8), aspect="equal")
        axis.axis("off")
    for axis, day, text in ((axes.flat[0], first, labels[0]), (axes.flat[-1], last, labels[1])):
        axis.text(-0.4, 6.3, f"{day.day} {months[day.month - 1]} : {text}", fontsize=9)
    figure.suptitle(title, x=0.12, ha="left")
    return figure
