import csv
import html
import json
from abc import ABC, abstractmethod
from pathlib import Path


class Exporter(ABC):

    @abstractmethod
    def export(self, expenses, path):
        """Write expenses to the file at path."""

    def target(self, name):
        return Path(f"{name}.{self.extension()}")

    @abstractmethod
    def extension(self):
        """Return file extension without dot."""


class CsvExporter(Exporter):
    def extension(self):
        return "csv"

    def export(self, expenses, path):
        with Path(path).open("w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f, delimiter=";")
            writer.writerow(["date", "category", "amount", "comment"])
            for e in expenses:
                writer.writerow([e.date, e.category, f"{e.amount:.2f}", e.comment])


class JsonExporter(Exporter):
    def extension(self):
        return "json"

    def export(self, expenses, path):
        with Path(path).open("w", encoding="utf-8") as f:
            json.dump([e.to_dict() for e in expenses], f, indent=2, ensure_ascii=False)


class TxtExporter(Exporter):

    def extension(self):
        return "txt"

    def export(self, expenses, path):
        rows = [(e.date, e.category, f"{e.amount:.2f}", e.comment) for e in expenses]
        headers = ("date", "category", "amount", "comment")
        widths = [max(len(str(r[i])) for r in [headers, *rows]) for i in range(4)]

        def fmt(row):
            return "  ".join(str(row[0]).ljust(widths[0]) if i == 0 else
                             str(row[i]).rjust(widths[i]) if i == 2 else
                             str(row[i]).ljust(widths[i]) for i in range(4)).rstrip()

        total = sum(e.amount for e in expenses)
        lines = [fmt(headers), "-" * len(fmt(headers))]
        lines += [fmt(r) for r in rows]
        lines += ["-" * len(fmt(headers)), f"total: {total:.2f} ({len(rows)} records)"]
        Path(path).write_text("\n".join(lines) + "\n", encoding="utf-8")


class HtmlExporter(Exporter):

    def extension(self):
        return "html"

    def export(self, expenses, path):
        rows = "\n".join(
            "    <tr><td>{}</td><td>{}</td><td class=\"num\">{:.2f}</td><td>{}</td></tr>".format(
                html.escape(e.date), html.escape(e.category), e.amount, html.escape(e.comment))
            for e in expenses)
        total = sum(e.amount for e in expenses)
        page = f"""<!DOCTYPE html>
<html lang="uk">
<head>
  <meta charset="utf-8">
  <title>Expense report</title>
  <style>
    body {{ font-family: sans-serif; margin: 2rem; }}
    table {{ border-collapse: collapse; }}
    th, td {{ border: 1px solid #999; padding: 4px 10px; }}
    th {{ background: #eee; }}
    td.num {{ text-align: right; }}
  </style>
</head>
<body>
  <h1>Expense report</h1>
  <table>
    <tr><th>date</th><th>category</th><th>amount</th><th>comment</th></tr>
{rows}
    <tr><th colspan="2">total ({len(expenses)} records)</th><th class="num">{total:.2f}</th><th></th></tr>
  </table>
</body>
</html>
"""
        Path(path).write_text(page, encoding="utf-8")