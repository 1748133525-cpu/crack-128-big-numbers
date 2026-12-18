import sys, math, random
sys.setrecursionlimit(10000)
random.seed(1234567)

def is_prime(n):
    if n < 2: return False
    small = [2,3,5,7,11,13,17,19,23,29,31,37]
    for p in small:
        if n % p == 0: return n == p
    d = n - 1; s = 0
    while d % 2 == 0: d //= 2; s += 1
    # deterministic for 64-bit
    for a in [2,325,9375,28178,450775,9780504,1795265022]:
        if a % n == 0: continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1: continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else:
            return False
    return True

def pollard(n):
    if n % 2 == 0: return 2
    if n % 3 == 0: return 3
    while True:
        c = random.randrange(1, n)
        f = lambda x: (x * x + c) % n
        x = random.randrange(0, n); y = x; d = 1
        while d == 1:
            x = f(x); y = f(f(y))
            d = math.gcd(abs(x - y), n)
        if d != n: return d

def factor(n, out):
    if n == 1: return
    if is_prime(n): out.append(n); return
    d = pollard(n)
    factor(d, out); factor(n // d, out)

def main():
    data = list(map(int, sys.stdin.read().split()))
    if not data: return
    n, xs = data[0], data[1:1+data[0]]
    lines = []
    for x in xs:
        out = []; factor(x, out); out.sort()
        lines.append(' '.join(map(str, out)))
    sys.stdout.write('\n'.join(lines))

if __name__ == '__main__':
    main()
