# 풀이 1
def solution(intStrs, k, s, l):
    return [int(string[s:(s+l)]) for string in intStrs if int(string[s:(s+l)]) > k]
