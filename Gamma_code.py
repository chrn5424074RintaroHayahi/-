#Unary.py
import sys
from csclib import *
from RadixSort_ans import RadixSort
from CountingSort_ans import CountingSort
from BITDECOMPOSITION import BitDecomposition
from Unary_code import Unary_code_enc, Unary_code_dec
from log import Log
from UNITV import UNITV_no_precompute

def Sum(X):
  n = len(X)
  sum = Share().const(1, 0, X.order())
  for i in range(n):
    sum += X[i]
  return sum

def Gamma_code_enc(X, q):
  n = len(X)
  D = Share().const(n, 0, q)
  U = [None] * n
  for i in range(n):
    d, b = Log(X[i], q)
    D[i] = d-1
    U[i] = b
  print("D", D)
  B = Unary_code_enc(D, X.order()-1)
  print("B", B)

  s = Sum(D)
  H_len = s.reveal().get()[0] + n
  print("H_len", H_len)
  H = B[0:H_len]
  print("H", H)

  u = len(U[0])-1
  I = Share().const(n * u, 0, 2)
  for i in range(n):
    print("U ", i, U[i])
    U2 = U[i][0:u]
    for j in range(1,u):
      U2[j] += U2[j-1]
    print("U2 ", i, U2)
    I[i*u+1:(i+1)*u] = U2
  print("I", I)
  k2 = blog(n * u) + 1
  q2 = 1 << k2
  pi = CountingSort(I, q2)

  XB = Share().const(n * u, 0, q)
  for i in range(n):
    x = BitDecomposition(X[i], q)
    for j in range(len(x)):
      XB[i*u+j] = x[len(x)-1-j]
  print("XB", XB)
  Z = XB.AppInvPerm(pi)
  print("Z", Z)
  L = Z[n*u - H_len + n : n*u]
  print("H", H)
  print("L", L)
  return H, L

def Gamma_code_dec(H, L, n:int, d:int):
  q = 1 << d
  X = Unary_code_dec(H, n, q)
  print("X", X)
  U = UNITV_no_precompute(X, 2)
  V = [None] * n
  for i in range(n):
    U[i] = U[i][d-1:-1:-1] # 逆順に並び替える
    print("U[", i, "]", U[i])
    V[i] = rshift(U[i], 0)
    for j in range(1,n):
      V[i][j] += V[i][j-1]
    print("V[", i, "]", V[i])
  U = Share().serialize(U)
  V = Share().serialize(V)
  print("U", U)
  print("V", V)
  print("L", L)
  Lp = ([0] * (len(V)-len(L))) @ L
  print("Lp", Lp)
  pi = CountingSort(V, q)
  Y = Lp.shrink(2).AppPerm(pi)
  print("Y", Y)
  Z = Y + U
  print("Z", Z)
  ans = Share().const(n, 0, q)
  for i in range(n):
    ans[i] = Z[i*d].extend(q) # Z の一番上の桁の値
    # 課題5-4 この後を作成
    # ans[i] に Z を足していく
    for j in range(1, d):
      ans[i] = 2 * ans[i] + Z[i*d+j].extend(q)

  print("ans", ans)
  return ans

def main():
  xp = [2, 9, 1, 5]
  x = Share(xp, 16)
  s = sum(xp) + len(xp)
  print("s", s)
  k = blog(s) + 1
  q = 1 << k
  H, L = Gamma_code_enc(x, q)
  print("H", H)
  print("L", L)

  Gamma_code_dec(H, L, len(xp), 4)

if __name__ == '__main__':
  party = -1

  args = sys.argv
  if len(args) >= 2:
    party = int(args[1])
  Csclib_start(party)

  main()
