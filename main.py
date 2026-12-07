import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    m = [0] + list(map(int, data[1:n+1]))
    a = list(map(int, data[n+1:2*n+1]))
    b = list(map(int, data[2*n+1:3*n+1]))
    p = [0] * (n + 1)
    
    for ai, bi in zip(a, b):
        p[bi] = ai
    
    gmin = min(m[1:])
    
    seen = [False] * (n + 1)
    total = 0
    
    for i in range(1, n + 1):
        if seen[i]:
            continue
        suma_mas, cmin, dlugosc_cyklu, x = 0, 10**9, 0, i
        while not seen[x]:
            seen[x] = True
            suma_mas += m[x]
            cmin = min(cmin, m[x])
            dlugosc_cyklu += 1
            x = p[x]
        total += min(suma_mas + (dlugosc_cyklu - 2) * cmin, suma_mas + cmin + (dlugosc_cyklu + 1) * gmin)
    
    print(total)


main()