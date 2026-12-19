#Unary_code.py
import sys
from csclib import *
from RadixSort_ans import RadixSort
from CountingSort_ans import CountingSort

# m は X の総和
def Unary_code_enc(X, m:int):
  n = len(X)
  k = blog(n + m - 1) + 1
  q = 1 << k
  if X.order() < q:
    print("X.order() < q", X.order(), q)
    return None

  I = Share(tuple(range(1,m+1)), q)
  BI = Share((0,)*m, 2)
  AI = Share((1,)*n, 2)
  A = Share().const(n, 0, q)
  A[0] = X[0]
  for i in range(1, n):
    A[i] = A[i-1] + X[i]

  # 課題5-1 この後を作成
  C = I @ A
  B = BI @ AI
  pi = RadixSort(C, q)
  B = B.AppPerm(pi)

  return B

def Unary_code_dec(B, n:int, q:int):
  m = len(B) - n
  I = Share(tuple(range(0,len(B))), q)
  print("I", I)
  print("B", B)

  pi = CountingSort(B, q)
  Ip = I.AppInvPerm(pi)
  print("Ip", Ip)

  Z = Ip[-n:] # 末尾の n 個の要素
  print("Z", Z)

  # 課題5-2 この後を作成
  X = Share().const(n, 0, q)
  X[0] = Z[0]
  for i in range(1, n):
    X[i] = Z[i] - Z[i-1] - 1
  

  return X

def main():
  q = 16 # X の和 + A の長さ 以上

  Xp = [1, 3, 0, 2]
  X = Share(Xp, q)
  B = Unary_code_enc(X, sum(Xp))

  Unary_code_dec(B, len(Xp), q)

if __name__ == '__main__':
  party = -1

  args = sys.argv
  if len(args) >= 2:
    party = int(args[1])
  Csclib_start(party)

  main()
