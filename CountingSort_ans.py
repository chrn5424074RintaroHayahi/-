#CountingSort.py
import sys
from csclib import *
from EXTEND_ans import B2A

def CountingSort(x: Share, new_q: int) -> Share:
  n = len(x)
  e0 = B2A(1-x, new_q)
  e1 = B2A(x, new_q)
  #print("e0", e0)
  #print("e1", e1)

  s0 = Share().const(n, 0, new_q)
  s1 = Share().const(n, 0, new_q)
  acc = Share().const(1, -1, new_q)
  for i in range(n):
    acc += e0[i]
    s0[i] = s0[i] + acc
  for i in range(n):
    acc += e1[i]
    s1[i] += acc
  #print("s0", s0)
  #print("s1", s1)

  pi = IfThenElse(e1, s1, s0)
  #print("pi", pi)

  return pi

def main():
  q = 8

  x = Share([0, 1, 1, 0, 0, 1], 2)
  print("x", x)

  pi = CountingSort(x, q)
  y = x.AppInvPerm(pi)
  print("y", y)

if __name__ == '__main__':
  party = -1

  args = sys.argv
  if len(args) >= 2:
    party = int(args[1])
  Csclib_start(party)

  main()
