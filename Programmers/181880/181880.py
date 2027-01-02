# 풀이 1
def solution(num_list):
    total = 0
    for n in num_list:
        cnt = 0
        while n != 1:
            if n % 2 == 0:
                n /= 2
                cnt += 1
            else:
                n -= 1
                n /= 2
                cnt += 1
        total += cnt
    return total
