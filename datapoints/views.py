"""Charts shared by every edition."""

import matplotlib.pyplot as plt

VIOLET, ORANGE, GREY = "#5b4d9a", "#d9582a", "#c9c3d6"


def use_style() -> None:
    plt.rcParams.update({
        "axes.spines.top": False, "axes.spines.right": False, "axes.titlelocation": "left",
        "figure.figsize": (9, 4), "figure.dpi": 110, "svg.hashsalt": "datapoints",
    })


def bars(series, title: str, color: str = VIOLET, unit: str = " %", size=None):
    """Horizontal bars, labelled, first row on top."""
    figure, axis = plt.subplots(figsize=size)
    drawn = axis.barh([str(label) for label in series.index], series, color=color)
    axis.bar_label(drawn, fmt=lambda value: f"{value:g}{unit}", padding=4)
    axis.invert_yaxis()
    axis.set(title=title, xticks=[])
    axis.spines["bottom"].set_visible(False)
    return figure


def columns(series, title: str, highlight=None, unit: str = ""):
    """Vertical bars in time order. `highlight` marks the ones to notice, in orange."""
    figure, axis = plt.subplots()
    marked = [False] * len(series) if highlight is None else highlight
    drawn = axis.bar([str(label) for label in series.index], series, color=[ORANGE if m else VIOLET for m in marked])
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
        axis.plot(table[name], color=VIOLET)
        axis.fill_between(table.index, table[name], color=VIOLET, alpha=0.15)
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
    image = axis.imshow(index, cmap="PuOr_r", vmin=0, vmax=2, aspect="auto")
    axis.set_xticks(range(index.shape[1]), index.columns, rotation=45, ha="right")
    axis.set_yticks(range(len(index)), index.index)
    figure.colorbar(image, label=label, shrink=0.6)
    axis.set_title(title)
    return figure


def ten_people(table, title: str, note: str, unit: str = "days"):
    """Ten dots per row: when the sixth and the last get an answer.

    `table` has two columns, those two measures. The other dots are spread
    evenly between them: they illustrate, they are not measured.
    """
    figure, axis = plt.subplots(figsize=(9, 0.9 * len(table) + 1.2))
    for row, (sixth, last) in enumerate(table.itertuples(index=False)):
        early = [sixth * k / 6 for k in range(1, 7)]
        late = [sixth + (last - sixth) * k / 4 for k in range(1, 5)]
        axis.scatter(early, [row] * 6, s=70, color=VIOLET, alpha=[0.4] * 5 + [1])
        axis.scatter(late, [row] * 4, s=70, facecolor="white", edgecolor=ORANGE, linewidth=2)
        for value in (sixth, last):
            axis.annotate(f"{value:.0f} {unit}", (value, row), (0, -20), textcoords="offset points", ha="center")
    axis.set(title=title, yticks=range(len(table)), yticklabels=table.index, ylim=(len(table) - 0.4, -0.5), xlim=0)
    axis.set_xlabel(note, loc="left")
    return figure
