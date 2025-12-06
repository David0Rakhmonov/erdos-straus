import sys

def main():
    input = sys.stdin.read().split()
    n = int(input[0])
    a = list(map(int, input[1:1+n]))
    
    max_a = max(a)
    
    has_divisor = [0] * (max_a + 1)
    
    for num in a:
        has_divisor[num] = 1
    
    for i in range(1, max_a + 1):
        if has_divisor[i]:
            for j in range(2 * i, max_a + 1, i):
                has_divisor[j] = 1
    
    total_divisors = sum(has_divisor)
    
    ans = 0
    for length in range(1, min(n, total_divisors) + 1):
        val = total_divisors - length
        if val > ans:
            ans = val
    
    print(ans)

if __name__ == "__main__":
    main()