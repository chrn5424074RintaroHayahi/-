from csclib import *
from Gamma_code import Gamma_code_enc, Gamma_code_dec

Csclib_start(-1)
cases = [[2, 9, 1, 5], [1, 2, 3, 4], [15, 8, 7, 2], [4, 1, 1, 3]]
for xp in cases:
  h, l = [], []
  for x in xp:
    bits = bin(x)[2:]
    h += [0] * (len(bits)-1) + [1]
    l += [int(b) for b in bits[1:]]
  expected = Gamma_code_dec(Share(h, 2), Share(l, 2), 4, 4)
  assert list(expected.get()) == xp, (xp, expected.get())
  H, L = Gamma_code_enc(Share(xp, 16), 32)
  assert list(H.get()) == h, (xp, H.get(), h)
  assert list(L.get()) == l, (xp, L.get(), l)
  ans = Gamma_code_dec(H, L, 4, 4)
  assert list(ans.get()) == xp, (xp, ans.get())
  print("Decoded:", list(ans.get()))
print("Task 5-4: PASS (4 cases)")
