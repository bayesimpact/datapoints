"""Read ODS and Excel sheets, and the tables of an HTML page, with the standard library only."""

import html
import re
import xml.etree.ElementTree as ET
import zipfile
from html.parser import HTMLParser

TABLE = "{urn:oasis:names:tc:opendocument:xmlns:table:1.0}"
TEXT = "{urn:oasis:names:tc:opendocument:xmlns:text:1.0}"
CELL = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
LINK = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"


def ods(path, sheet: str) -> list[list[str]]:
    """Rows of one sheet, as the text shown on screen."""
    root = ET.fromstring(zipfile.ZipFile(path).read("content.xml"))
    for table in root.iter(TABLE + "table"):
        if table.get(TABLE + "name") != sheet:
            continue
        rows = []
        for line in table.iter(TABLE + "table-row"):
            row = []
            for cell in line:
                if cell.tag not in (TABLE + "table-cell", TABLE + "covered-table-cell"):
                    continue
                value = " ".join("".join(p.itertext()) for p in cell.iter(TEXT + "p")).strip()
                times = int(cell.get(TABLE + "number-columns-repeated", 1))
                row += [value] * (times if value or times < 50 else 1)
            while row and not row[-1]:
                row.pop()
            rows.append(row)
        return rows
    raise KeyError(sheet)


def xlsx(path, sheet: str) -> list[list[str]]:
    """Rows of one sheet, as stored: numbers keep every decimal."""
    book = zipfile.ZipFile(path)
    names = {s.get("name"): s.get(LINK) for s in ET.fromstring(book.read("xl/workbook.xml")).iter(CELL + "sheet")}
    files = {r.get("Id"): r.get("Target") for r in ET.fromstring(book.read("xl/_rels/workbook.xml.rels"))}
    shared = []
    if "xl/sharedStrings.xml" in book.namelist():
        shared = ["".join(t.text or "" for t in s.iter(CELL + "t")) for s in ET.fromstring(book.read("xl/sharedStrings.xml"))]
    rows = []
    for line in ET.fromstring(book.read("xl/" + files[names[sheet]].removeprefix("/xl/"))).iter(CELL + "row"):
        row = []
        for cell in line.iter(CELL + "c"):
            place = 0
            for letter in re.match(r"[A-Z]+", cell.get("r"))[0]:
                place = 26 * place + ord(letter) - 64
            row += [""] * (place - 1 - len(row))
            value = cell.findtext(CELL + "v") or "".join(t.text or "" for t in cell.iter(CELL + "t"))
            row.append(" ".join((shared[int(value)] if cell.get("t") == "s" else value).split()))
        while row and not row[-1]:
            row.pop()
        rows.append(row)
    return rows


class _Tables(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tables, self.cell = [], None

    def handle_starttag(self, tag, attrs):
        if tag == "table":
            self.tables.append([])
        elif tag == "tr" and self.tables:
            self.tables[-1].append([])
        elif tag in ("td", "th") and self.tables:
            self.cell = ""

    def handle_endtag(self, tag):
        if tag in ("td", "th") and self.cell is not None:
            self.tables[-1][-1].append(" ".join(self.cell.split()))
            self.cell = None

    def handle_data(self, data):
        if self.cell is not None:
            self.cell += data


def tables(path) -> list[list[list[str]]]:
    """Every table of a page."""
    parser = _Tables()
    parser.feed(path.read_text(encoding="utf-8"))
    return parser.tables


def text(path) -> str:
    """The words of a page, on one line."""
    page = re.sub(r"<(script|style).*?</\1>|<[^>]+>", " ", path.read_text(encoding="utf-8"), flags=re.S)
    return " ".join(html.unescape(page).split())
