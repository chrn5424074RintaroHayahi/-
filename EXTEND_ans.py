#EXTEND.py
import sys
import random
from csclib import *

# x の位数を縮小する．通信無し
def Shrink(x, new_q):
  n = len(x)

  x_raw = x.get()

  y = Share((0,)*n, new_q)
  y_raw = [0] * n
  for i in range(n):
    y_raw[i] = x_raw[i] % new_q
  y.set(y_raw)

  return y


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

# x の位数を new_q に拡大する．通信あり
# x の位数は2．
def B2A(x, new_q):
  n = len(x)
  q = x.order()

  if q != 2:
    #print("B2A: q = ", q)
    #return
    x = Shrink(x, 2)

  x_raw = x.get()
  #print("x_raw", x_raw)

  b = Share((0,)*n, new_q)
  b.set(x_raw)
  #print("b", b)
  alpha, beta = SEPARATE(b)
  #print("alpha", alpha)
  #print("beta", beta)
  
  # この後を実装（課題1-2）
  c = alpha * beta
  #print("c", c)

  b -= 2 * c
  return b

def IFThenElse(c, x, y):
  if c.order() == 2:
    c = B2A(c, x.order())

  # この後を実装（課題1-3）
  return c * x + (1-c) * y


def BitDecomposition(x, new_q):
  n = len(x)
  q = x.order()
  k = blog(q-1)+1

  x_raw = x.get()
  #print("x = ", x_raw)
  B = [[] for d in range(k)]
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
    b.set(b_raw)
    B[d] = b

  return B

def Extend(x, new_q):
  n = len(x)
  y = Share((0,)*n, new_q)

  B = BitDecomposition(x, new_q)
  d = 1
  for b in B:
    y += d * b
    d *= 2
  
  return y

def main():

  x = Share([0, 1, 0, 1, 0, 1, 0, 1], 2)
  b = B2A(x, 8)
  
  print("b = ", b)
  b.check()

  x = Share([0, 1, 2, 3, 4, 5, 6, 7], 8)
  B = BitDecomposition(x, 4)
  for b in B:
    print(b)

  y = Extend(x, 16)
  print("y", y)

if __name__ == '__main__':
  party = -1
  args = sys.argv
  if len(args) >= 2:
    party = int(args[1])
  Csclib_start(party)
  main()