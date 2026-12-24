"""An edition is one country and one year: its data, notebooks and views."""

import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent


class Edition:
    """Give access to the files of `<country>/<year>/`."""

    def __init__(self, country: str, year: int, root: Path = ROOT):
        self.country, self.year = country, year
        self.path = Path(root) / country / str(year)
        if not self.path.is_dir():
            raise FileNotFoundError(f"No edition in {country}/{year}")

    def __repr__(self) -> str:
        return f"Edition({self.country!r}, {self.year})"

    @property
    def tables(self) -> dict[str, str]:
        """Every table of the edition, with its description."""
        package = json.loads((self.path / "datapackage.json").read_text())
        return {r["name"]: r["description"] for r in package["resources"]}

    def load(self, name: str, index: str | None = None) -> pd.DataFrame:
        """Read one table of `data/`, optionally indexed by one of its columns."""
        table = pd.read_csv(self.path / "data" / f"{name}.csv")
        return table.set_index(index) if index else table

    def save(self, figure, name: str) -> Path:
        """Write a chart to `views/`, identical from one run to the next."""
        target = self.path / "views" / f"{name}.svg"
        target.parent.mkdir(exist_ok=True)
        figure.savefig(target, bbox_inches="tight", facecolor="white", metadata={"Date": None})
        return target


def editions(root: Path = ROOT) -> list[Edition]:
    """List every edition of the repository."""
    found = sorted(Path(root).glob("*/[0-9][0-9][0-9][0-9]/datapackage.json"))
    return [Edition(p.parent.parent.name, int(p.parent.name), root) for p in found]
