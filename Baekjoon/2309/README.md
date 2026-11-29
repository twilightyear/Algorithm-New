### [ Baekjoon ] 2309 : 일곱 난쟁이

### 🛠️ 풀이 접근 및 분석

-   **접근 1**
 - Bruteforce 를 사용하여, 조건이 맞는 7명을 찿는다면 범인 2명을 pop 한다. 여기서 for-else 문을 활용하여 조기 종료를 효과적으로 구성할 수 있다. 이렇게 한다면 O(N) 의 공간복잡도와 O(N^2) 의 시간복잡도가 발생한다.

### 📝 추후 개선점
 - 여기서 굳이 더 개선할 부분이라고 하면, 입력을 받는 부분에서 리스트 컴프리헨션으로 오버헤드를 적게 발생시키며, 간결하고 짧게 코드를 구성할 수 있다는 것이다. 기존에 Programmers 와 LeetCode 위주로 문제들을 풀어왔기에, 입력을 배열같은 형식이 아니라 직접 받는 문제가 매우 오랜만이라 익숙하지 않은 점은 분명히 존재한다. 앞으로도 이러한 요소를 고려하여 문제를 풀 수 있을 것 같다.

### 💻 풀이 코드

```python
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
```
