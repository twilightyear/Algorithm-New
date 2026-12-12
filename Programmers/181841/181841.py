#풀이 1
def solution(str_list, ex):
    return "".join(w for w in str_list if ex not in w)
