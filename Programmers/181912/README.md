### [ Programmers ] 배열 만들기 5

### 🛠️ 풀이 접근 및 분석
  - **접근 1**
    - 리스트 컴프리헨션과 if 문을 사용한다면 한줄로도 구성이 가능하다. intStrs 의 원소 개수 N, 내부 가장 긴 문자열의 길이 L 에 대하여 최악의 경우 O(N x L) 의 시간복잡도가 발생하며, O(L) 의 공간복잡도가 발생한다.

### 📝 추후 개선점
  - 현재 코드에서 슬라이싱된 동일한 부분 문자열을 2번 계산하고 있다. 이 부분을 바다코끼리 연산자를 통하여 if 문 부분에서 대입과 비교를 진행하고 나머지 부분에서는 변수를 그대로 사용할 수 있다.

### 💻 풀이 코드

```python
# 풀이 1
def solution(intStrs, k, s, l):
    return [int(string[s:(s+l)]) for string in intStrs if int(string[s:(s+l)]) > k]
```
