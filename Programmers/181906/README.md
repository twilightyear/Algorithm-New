### [ Programmers ] 접두사인지 확인하기

### 🛠️ 풀이 접근 및 분석
  - **접근 1**
    - 접두사 is_prefix 의 길이만큼 my_string 을 슬라이싱한 문자열을 is_prefix 원본과 대조한 bool 결과를 int 로 변환해준다면 한줄로 깔끔하게 풀이가 가능하다. my_string 의 길이 N 에 대하여 최악의 경우 O(N) 의 시간복잡도와 공간복잡도를 가진다.

### 📝 추후 개선점
  - 이번 풀이는 startswith 함수로 그냥 쉽게 풀이할 수 있는 문제였다. 최근 항상 느끼는 것이, 바퀴를 재발명하지 말라는 표현을 실감하면서 개발을 하고 있다. 물론 코드 테스트 연습에서 할 말은 아니지만, 충분히 효율적인 방안을 모색하고 활용하는 방식은 항상 잊지 말아야할 것이다.

### 💻 풀이 코드

```python
# 풀이 1
def solution(my_string, is_prefix):
    return int(my_string[:len(is_prefix)] == is_prefix)
```
