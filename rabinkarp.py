import collections

def find_pattern(corpus, pattern): # corpus: List[int], pattern: List[int]
    d = 256
    text_value = 0
    pattern_value = 0
    prime = 31
    n = len(corpus)
    m = len(pattern)
    left_scaled_value = 1
    output = []

    for _ in range(m - 1):
        left_scaled_value = (left_scaled_value * d) % prime
    
    for i in range(m):
        text_value = (text_value * d + corpus[i]) % prime
        pattern_value = (pattern_value * d + pattern[i]) % prime

    for i in range(n - m + 1):
        if text_value == pattern_value:
            if corpus[i:i+m] == pattern:
                output.append(i)
        
        text_value = (text_value - left_scaled_value * corpus[i]) % prime
        if i + m < n:
            text_value = (text_value * d + corpus[i+m]) % prime
    
    return output

t = [3, 5, 6, 2, 5, 6, 2, 5, 6, 2, 5, 6, 8, 1, 200, 5, 6, 2, 5, 6, 8]
p = [5, 6, 2, 5, 6]

print(find_pattern(t, p))