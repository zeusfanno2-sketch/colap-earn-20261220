import sys, os, math

def primes_upto(n):
    s = bytearray(b'\x01') * (n + 1)
    s[0:2] = b'\x00\x00'
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i:n + 1:i] = b'\x00' * (((n - i * i) // i) + 1)
    return [i for i in range(2, n + 1) if s[i]]

SMALL = primes_upto(1000)

def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while not (d & 1):
        d >>= 1
        s += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True

def pollard(n):
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    c = 1
    while True:
        y = 2
        r = 1
        g = 1
        m = 128
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                q = 1
                lim = min(m, r - k)
                for _ in range(lim):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = math.gcd(q, n)
                k += lim
            r <<= 1
        if g == n:
            while True:
                ys = (ys * ys + c) % n
                g = math.gcd(abs(x - ys), n)
                if g > 1:
                    break
        if g != n:
            return g
        c += 1

def factorize(n, fac):
    for p in SMALL:
        if p * p > n:
            break
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            fac[p] = fac.get(p, 0) + e
    stack = [n] if n > 1 else []
    while stack:
        x = stack.pop()
        if x == 1:
            continue
        if is_prime(x):
            fac[x] = fac.get(x, 0) + 1
            continue
        r = math.isqrt(x)
        if r * r == x:
            stack.append(r)
            stack.append(r)
            continue
        d = pollard(x)
        stack.append(d)
        stack.append(x // d)

CACHE = {}

def divisor_sum(n):
    hit = CACHE.get(n)
    if hit is not None:
        return hit
    if n == 1:
        ans = 1
    elif is_prime(n):
        ans = n + 1
    else:
        fac = {}
        factorize(n, fac)
        ans = 1
        for p, e in fac.items():
            ans *= (p ** (e + 1) - 1) // (p - 1)
    CACHE[n] = ans
    return ans

def solve_case(text):
    tokens = text.split()
    if not tokens:
        return ''
    n = int(tokens[0])
    vals = [int(x) for x in tokens[1:1 + n]]
    return '\n'.join(str(divisor_sum(v)) for v in vals) + '\n'

def main():
    inp = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    try:
        names = sorted(os.listdir(inp))
    except OSError:
        # local stdin fallback
        sys.stdout.write(solve_case(sys.stdin.read()))
        return
    os.makedirs(out, exist_ok=True)
    for name in names:
        if not name.endswith('.in'):
            continue
        path = os.path.join(inp, name)
        if not os.path.isfile(path):
            continue
        with open(path, 'r', encoding='utf-8') as f:
            text = f.read()
        result = solve_case(text)
        with open(os.path.join(out, name[:-3] + '.out'), 'w', encoding='utf-8') as f:
            f.write(result)

if __name__ == '__main__':
    main()
