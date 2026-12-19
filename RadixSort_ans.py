#test15.py
import sys
from csclib import *
from BITDECOMPOSITION import *
from CountingSort_ans import CountingSort

def RadixSort(x: Share, q: int) -> Share:
  n = len(x)
  pi = Share().const(n, 0, q)
  pi.setperm() # [0,1,...,n-1]

  xb = BitDecomposition(x, 2)
  #xb = xb.get()

  k = len(xb)
  for i in range(0, k):
    y = xb[i].AppPerm(pi)       # これまでのソートを表す置換を適用
    #print("i, y", i, y)
    sigma = CountingSort(y, q)  # i ビット目での計数ソート
    #print("i, sigma", i, sigma)
    pi = pi.AppInvPerm(sigma)   # これまでのソートを表す置換を更新
    #print("i, pi", i, pi)
  return pi

def main():
  q = 8

  x = Share([1, 3, 7, 5, 1, 2], q)
  print("x")
  x.print()

  pi = RadixSort(x, q)
  print("pi", pi)

  y = x.AppPerm(pi)
  print("y", y)

if __name__ == '__main__':
  party = -1

  args = sys.argv
  if len(args) >= 2:
    party = int(args[1])
  Csclib_start(party)

  main()
