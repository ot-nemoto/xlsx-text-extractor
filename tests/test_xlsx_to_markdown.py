"""Tests for :mod:`src.xlsx_to_markdown`."""

import pandas as pd

from src.xlsx_to_markdown import xlsx_to_markdown


def make_sample_xlsx(path: str):
    """Create a sample xlsx file with two sheets for testing."""
    # 2つのシートを作る
    df1 = pd.DataFrame({"a": [1, 2], "b": [3, 4]})
    df2 = pd.DataFrame({"x": ["foo"], "y": ["bar"]})
    with pd.ExcelWriter(path, engine="openpyxl") as w:
        df1.to_excel(w, sheet_name="Sheet1", index=False)
        df2.to_excel(w, sheet_name="Other", index=False)


def test_xlsx_to_markdown(tmp_path):
    """xslx_to_markdown が期待したヘッダとCSVを返すことを検証する."""
    p = tmp_path / "sample.xlsx"
    make_sample_xlsx(str(p))
    md = xlsx_to_markdown(str(p))
    assert "## Sheet1" in md
    assert "## Other" in md
    assert "a,b" in md
    assert "x,y" in md
