#Unary.py
import sys
from csclib import *
#from RadixSort_ans import RadixSort
from CountingSort_ans import CountingSort
from BITDECOMPOSITION import BitDecomposition

def Log(x, q:int):
  xb = BitDecomposition(x, 2)
  for i in range(len(xb)):
    print("xb[", i, "]", xb[i])
  d = len(xb)
  X = Share().const(d+1, 0, 2)
  for i in range(d):
    X[i] = 1 - xb[d-1-i][0]
  X[d] = 0
  print("X", X)
  D = Share().const(d+1, 0, q)
  for i in range(d+1):
    D[i] = d-i
  pi = CountingSort(X, q)
  #print("pi", pi)

  #課題 5-3 この後を作成
  # D をソートした Dp を作る
  Dp = D.AppInvPerm(pi)

  ans = Dp[0] # 桁数
  print("ans", ans)

  B = Share().const(d+1, 0, 2)
  B[0] = 1 # B = 1,0,0,...,0
  #課題 5-3 この後を作成
  # B を pi に従って並び替えた Bp を作る
  Bp = B.AppPerm(pi)


  return ans, Bp

def main():
  q = 16

  xp = [0b01001101]
  x = Share(xp, 256)
  d, B = Log(x, q)
  print("d", d)
  print("B", B)

if __name__ == '__main__':
  party = -1

  args = sys.argv
  if len(args) >= 2:
    party = int(args[1])
  Csclib_start(party)

  main()
