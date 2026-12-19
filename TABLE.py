#TABLE.py
import sys
import random
from csclib import *

# 表引きの事前計算を n 個分生成 (オフライン計算)
def TableLookup_precompute(n, T, new_q):
  _party = global_vals.party
  
  l = len(T)
  table_share = [None] * n
  r_array = [0] * n
  k = blog(l-1)+1 # l のビット数
  L = 1 << k # l 以上の最小の 2 のべき乗

  for i in range(n):
    vec = None
    if _party <= 0: # party 0 が TABLE を生成する
      r = random.randint(0, L-1)
      r_array[i] = r
      vec = T[r:] + T[:r] # 回転させる

    table_share[i] = Share(vec, new_q) # party 0 がシェアを作成し，party 1, 2 に送信する
    #print("i=", i, "r=", r_array[i], "table_share=", table_share[i])

  r_share = Share(r_array, L) # party 0 がシェアを作成し，party 1, 2 に送信する

  return r_share, table_share

# x で表を回転する (オンライン計算)
# x の位数は，TableLookup_precompute で生成した表の長さと同じである必要がある
def BlindRotate_online(x, T):
  n = len(x)
  r, er = T
  L = len(er[0])
  if x.order() != L:
    print("BlindRotate_online: x.order() = {}, but L = {}".format(x.order(), L))
    return None

  p = (x - r).reveal().get()
  ans = [None] * n
  for i in range(n):
    r = (L + p[i]) % L 
    v = er[i]
    #print("i=", i, "p=", p[i], "r=", r, "v=", v)
    ans[i] = v[r:] @ v[:r] # 回転させる

  return ans

def TableLookup(x, T):
  n = len(x)
  X = BlindRotate_online(x, T)
  ans = X[0][0]
  for i in range(1, n):
    ans @= X[i][0] # シェアの配列の連結
  return ans

def main():
  q = 8
  table = [i for i in range(q)]

  x = Share([0,1,2,3,4], q)
  print("x", x)

  T = TableLookup_precompute(len(x), table, q)

  result = BlindRotate_online(x, T)
  for i in range(len(result)):
    print("result[{}] = {}".format(i, result[i]))

  result = TableLookup(x, T)
  print("result = {}".format(result))

if __name__ == '__main__':
  party = -1

  args = sys.argv
  if len(args) >= 2:
    party = int(args[1])
  Csclib_start(party)

  main()
