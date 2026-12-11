### [ Programmers ] 길이에 따른 연산

### 🛠️ 풀이 접근 및 분석

-   **접근 1**
  - 삼항 연산자를 이용하여 두 조건을 풀 수 있게 구성했으며, math 라이브러리의 prod 함수를 사용하여 한번에 곱셈이 가능하도록 구성했다. 이렇게 한다면 num_list 의 길이 N 에 대하여 O(N) 의 시간복잡도와 O(1) 의 공간복잡도가 발생한다.

### 📝 추후 개선점
  - 다른 사람들도 대부분 prod 라는 함수를 사용하긴 했지만, eval 과 join 을 사용하는 풀이가 인상적이였다. 효율적이지는 못한 코드라는 것이 내 생각이지만, 생각해보지 못한 접근법이라 신선했던 것 같다.

### 💻 풀이 코드

```python
#풀이 1
import math

def solution(num_list):
    return sum(num_list) if len(num_list) >= 11 else math.prod(num_list)
```
