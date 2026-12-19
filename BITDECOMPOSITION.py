#BITDECOMPOSITION.py
import sys
import random
from csclib import *

# シェア pa = (a1, a2) を a = (a1, 0) と b = (0, a2) に分割する．通信無し
def SEPARATE(pa):
  n = len(pa)
  q = pa.order()

  a = Share((0,) * n, q)
  b = Share((0,) * n, q)
  if global_vals.party <= 1:
    a.set(pa.get())
    b.set((0,) * n)
  else:
    a.set((0,) * n)
    b.set(pa.get())

  return a, b

def BitDecomposition_v1(x, new_q):
  n = len(x)
  q = x.order()
  k = blog(q-1)+1

  x_raw = x.get()
  #print("x = ", x_raw)
  B = [[] for _ in range(k)]
  for d in range(k):
    b = Share((0,)*n, new_q)
    b_raw = [0] * n
    for i in range(n):
      b_raw[i] = x_raw[i] % 2
      x_raw[i] = x_raw[i] // 2
    b.set(b_raw)
    B[d] = b
    if d == k-1:
      break
    alpha, beta = SEPARATE(b)
    #print("alpha = ", alpha)
    #print("beta = ", beta)
    c = alpha * beta
    #print("c = ", c)
    c_raw = c.get()
    for i in range(n):
      x_raw[i] += c_raw[i]
    #print("x = ", x_raw)

  return B

def bitdecomposition_plain(x, q):
  k = blog(q-1)+1
  B = [0] * k
  for d in range(k):
    B[d] = x % 2
    x >>= 1
  return B

def BitDecomposition(x, new_q):
  return BitDecomposition_v1(x, new_q)

def main():

  x0 = Share([0, 1, 25, 100, 255], 256)
  ans = BitDecomposition_v1(x0, 2)
  print("ans = ", ans)

if __name__ == '__main__':
  party = -1
  args = sys.argv
  if len(args) >= 2:
    party = int(args[1])
  print("party = ", party)
  Csclib_start(party)
  main()