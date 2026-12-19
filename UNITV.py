#UNITV.py
import sys
import random
from csclib import *

from TABLE import *

# 長さ l の UNITV を n 個生成 (オフライン計算)
def UNITV_precompute(n, l, new_q):
  vec = [0] * l
  vec[0] = 1

  table = TableLookup_precompute(n, vec, new_q)
  return table

# シェア x を UNITV に変換する (オンライン計算)
# x の位数は，UNITV_precompute で生成した UNITV の長さと同じである必要がある
def UNITV_online(x, T):
  n = len(x)
  q = x.order()

  X = BlindRotate_online(q-x, T)
  return X

# 事前計算無しに UNITV を生成する
def UNITV_no_precompute(x, new_q):
  T = UNITV_precompute(len(x), x.order(), new_q)
  return UNITV_online(x, T)

def main():
  q = 8
  x = Share([0,1,2,3,4], q)
  print("x", x)

  T = UNITV_precompute(len(x), x.order(), 2)

  result = UNITV_online(x, T) # 事前計算した表を使って計算
  for i in range(len(result)):
    print("result[{}] = {}".format(i, result[i]))


if __name__ == '__main__':
  party = -1

  args = sys.argv
  if len(args) >= 2:
    party = int(args[1])
  Csclib_start(party)

  main()
