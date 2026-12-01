# 풀이 1
num = str(input())
result = [0]*10

for i in num:
  result[int(i)] += 1

result[6] = (result[6] + result[9] + 1) // 2
result[9] = 0

print(max(result))
