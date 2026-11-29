# 풀이 1
arr = []
for _ in range(9):
  arr.append(int(input()))

s = sum(arr)

for i in range(9):
  for j in range(i + 1, 9):
    if s - (arr[i] + arr[j]) == 100:
      arr.pop(j)
      arr.pop(i)
      break
  else:
    continue
  break

print(*sorted(arr), sep='\n')
