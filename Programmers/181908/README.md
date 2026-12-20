### [ Programmers ] 접미사인지 확인하기

### 🛠️ 풀이 접근 및 분석
  - **접근 1**
    - 슬라이싱을 이용한 문자열 추출한 부분과 is_suffix 부분을 비교하면 쉽게 풀 수 있다. 문자열 my_string 의 길이 L 에 대하여 최악의 경우 O(L) 의 시간복잡도와 공간복잡도가 발생한다.

### 📝 추후 개선점
  - stirng 함수에서 endswith() 가 존재하며, 많은 사람들이 해당 풀이로 문제를 해결한 것을 알게 되었다. 항상 느끼지만, 파이썬에서는 파이썬답게 풀어야한다고 생각하기에, 이러한 부분에서는 항상 배워가는 것 같다.

### 💻 풀이 코드

```python
# 풀이 1
def solution(my_string, is_suffix):
    return int(my_string[-len(is_suffix):] == is_suffix)
```
