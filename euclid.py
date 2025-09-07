def find_gcd(n1, n2):
    if n1 < n2:
        n1, n2 = n2, n1
    
    while n1 % n2 != 0:
        r = n1 % n2
        n1, n2 = max(r, n2), min(r, n2)
    return n2

print(find_gcd(7, 27))