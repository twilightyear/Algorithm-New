### [ Programmers ] 배열에서 문자열 대소문자 변환하기

### 🛠️ 풀이 접근 및 분석
  - **접근 1**
    - strArr 의 모든 항목을 전부 순회하며, 인덱스가 홀수인 경우에는 대문자로, 짝수인 경우에는 소문자로 전환하여 초기화해둔 배열에 추가하는 방식으로 구성했다 strArr 의 원소의 개수 N 과, 가장 긴 문자열의 길이 M 에 대하여 최악의 경우 O(N x M) 의 시간복잡도와 공간복잡도가 발생한다.

### 📝 추후 개선점
  - enumerate 로 인덱스와 값을 한번에 순회하는 방법을 사용하면 더 간결하게 코드를 구성하여 직관적인 코드 구성을 할 수 있다라는 것을 망각하고 있었다. 이러한 기본적인 코드 구성 방법은 항상 익숙해야할 것이다.

### 💻 풀이 코드

```python
# 풀이 1
def solution(strArr):
    result = []
    for i in range(len(strArr)):
        if i % 2 == 0:
            result.append(strArr[i].lower())
        else:
            result.append(strArr[i].upper())
    return result
```
