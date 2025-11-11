"""Utilities to convert .xlsx sheets to CSV-formatted Markdown blocks.

This module exposes :func:`xlsx_to_markdown` which reads an Excel file and
returns a Markdown string containing each sheet as a CSV code block.
"""

from __future__ import annotations

import io
import sys

import pandas as pd


def sheet_to_markdown_csv(df: pd.DataFrame) -> str:
    r"""Return DataFrame as a CSV string inside a Markdown code block.

    If the DataFrame is empty, returns the string ``(empty)\n``.
    """
    # CSV 文字列を作る
    buf = io.StringIO()
    df.to_csv(buf, index=False)
    csv_text = buf.getvalue().strip()
    if csv_text == "":
        return "(empty)\n"
    # マークダウンコードブロックに入れて返す
    return f"```csv\n{csv_text}\n```\n"


def xlsx_to_markdown(path: str) -> str:
    """Read ``path`` (an .xlsx file) and return all sheets as Markdown.

    Each sheet is preceded by a header "## <name>" followed by a
    ```csv``` code block with the CSV contents.
    """
    xls = pd.ExcelFile(path)
    parts: list[str] = []
    for name in xls.sheet_names:
        df = xls.parse(name)
        parts.append(f"## {name}\n")
        parts.append(sheet_to_markdown_csv(df))
    return "\n".join(parts)


def _main(argv: list[str] | None = None) -> int:
    argv = argv if argv is not None else sys.argv[1:]
    if not argv:
        print("Usage: python -m src.xlsx_to_markdown <file.xlsx>")
        return 2
    path = argv[0]
    out = xlsx_to_markdown(path)
    print(out)
    return 0


if __name__ == "__main__":
    raise SystemExit(_main())
