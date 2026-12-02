# 풀이 1
def solution(arr):
    result = []
    for i in range(len(arr)):
        result.extend([arr[i]]*arr[i])
    return result
