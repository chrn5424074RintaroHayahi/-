from csclib import *
from Unary_code import Unary_code_enc

Csclib_start(-1)
X = Share([1, 3, 0, 2], 16)
B = Unary_code_enc(X, 6)
B.print()
assert list(B.get()) == [0, 1, 0, 0, 0, 1, 1, 0, 0, 1]
print("Task 5-1: PASS")
