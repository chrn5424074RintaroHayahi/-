from csclib import *
from log import Log
from contextlib import redirect_stdout
from io import StringIO

Csclib_start(-1)
for x in range(256):
  with redirect_stdout(StringIO()):
    d, B = Log(Share([x], 256), 16)
  k = x.bit_length()
  expected = [0] * 9
  expected[8-k] = 1
  assert list(d.get()) == [k], (x, d.get())
  assert list(B.get()) == expected, (x, B.get())
print("Task 5-3: PASS (256 cases)")
