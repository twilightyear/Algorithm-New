### [ Programmers ] 글자 지우기

### 🛠️ 풀이 접근 및 분석
  - **접근 1**
    - enumerate 로 인덱스와 값을 한번에 순회하면서 원하지 않는 인덱스면 추가를 안하고, 원하는 인덱스일 경우에만 추가하도록 구성했다. pop 을 사용할까 생각했지만, 그렇게 한다면 배열의 인덱스 순서가 뒤바뀔 것을 고려하여 이렇게 구성했다. my_string 의 길이 L 에 대하여 최악의 경우 O(L) 의 시간복잡도와 공간복잡도가 발생한다.

### 📝 추후 개선점
  - 다른 사람의 풀이를 살펴보니 리스트 컴프리헨션과 enumerate 를 같이 쓴 코드가 인상적이였다. 사실 크게 핵심 로직이 다른 것은 아니지만, 이러한 구성으로 짧고 간결한 풀이를 쓰는 습관을 들이고싶다.

### 💻 풀이 코드

```python
# 풀이 1
def solution(my_string, indices):
    result = ""
    for i, c in enumerate(my_string):
        if i not in indices:
            result += my_string[i]
    return result
```
