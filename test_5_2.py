from csclib import *
from Unary_code import Unary_code_enc, Unary_code_dec

Csclib_start(-1)
cases = [[1, 3, 0, 2], [0, 0, 0], [0, 2, 0], [3], [0], [2, 1, 4]]
for xp in cases:
  q = 1 << max(1, (sum(xp)+len(xp)-1).bit_length())
  bits = [b for x in xp for b in ([0]*x+[1])]
  B = Share(bits, 2)
  X = Unary_code_dec(B, len(xp), q)
  assert list(X.get()) == xp, (xp, X.get())
  if sum(xp) > 0:
    C = Unary_code_enc(Share(xp, q), sum(xp))
    assert list(C.get()) == bits, (xp, C.get())
    assert list(Unary_code_dec(C, len(xp), q).get()) == xp
  print("Decoded:", list(X.get()))
print("Task 5-2: PASS")
