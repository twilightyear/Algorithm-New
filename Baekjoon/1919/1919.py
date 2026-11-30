"""
# 풀이 1
str1 = sorted(str(input()))
str2 = sorted(str(input()))

for c in str1[:]:
  if c in str2[:]:
    str2.remove(c); str1.remove(c)

print(len(str1) + len(str2))
"""

# 풀이 2 (풀이 1 수정)
str1 = list(str(input()))
str2 = list(str(input()))

for c in str1[:]:
  if c in str2[:]:
    str2.remove(c); str1.remove(c)

print(len(str1) + len(str2))
