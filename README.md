# XLSX to Markdown CSV

この小さなツールは、.xlsx ファイルを読み込み、各シートを CSV 形式のテーブルとしてマークダウン出力します。

使い方:

Python 3.8+ を推奨します。

インストール:

```bash
pip install -r requirements.txt
```

簡単なスクリプト使用例:

```python
from src.xlsx_to_markdown import xlsx_to_markdown

md = xlsx_to_markdown("sample.xlsx")
print(md)
```

CLI:

```bash
python -m src.xlsx_to_markdown sample.xlsx
```
