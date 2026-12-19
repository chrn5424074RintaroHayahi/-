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

課題5-3：整数の2進数での桁数と最上位の1の位置を求める。

```bash
python test_5_3.py
python log.py
```

入力77 (01001101)、期待される桁数7、位置ベクトル `[0, 1, 0, 0, 0, 0, 0, 0, 0]`。

課題5-4：ガンマ符号の復号。

```bash
python test_5_4.py
python Gamma_code.py
```

配布例 `[2, 9, 1, 5]` の上位部と下位部を復号し、元の整数列に戻ることを検証する。
