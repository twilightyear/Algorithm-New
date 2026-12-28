### [ Programmers ] 공백으로 구분하기 1

### 🛠️ 풀이 접근 및 분석
  - **접근 1**
    - python 의 split() 함수를 사용하여 쉽게 풀 수 있다. my_string 의 길이 N 에 대하여 최악의 경우 O(N) 의 시간복잡도와 공간복잡도가 발생한다.

### 📝 추후 개선점
  - 다른 사람의 풀이를 살펴보니 사실 다들 동일하게 풀었다. 가장 파이썬답게 푼 것이 아닌가 싶다.

### 💻 풀이 코드

```python
# 풀이 1
def solution(my_string):
    return my_string.split()
```
