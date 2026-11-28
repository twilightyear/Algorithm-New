# 풀이 1
import math

N = int(input())
Y, M = 0, 0

l = list(map(int, input().split()))

for P in l:

  Y += (P // 30 + 1) * 10
  M += (P // 60 + 1) * 15

if Y > M:
  print(f"M {M}")
elif Y < M:
  print(f"Y {Y}")
else:
  print(f"Y M {Y}")
