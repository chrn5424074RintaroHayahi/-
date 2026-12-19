# 暗号理論 第5回

課題5-1：Unary符号の符号化。
課題5-2：Unary符号の復号。

配布コードの課題箇所を実装。GitHub Actionsで各課題を検証する。

```bash
python -m pip install csclib==202607311
python test_5_1.py
python test_5_2.py
python Unary_code.py
```

入力: `1 3 0 2`。
符号化: `0 1 0 0 0 1 1 0 0 1`。
復号: `1 3 0 2`。
