edges = [(0, 1, 4), (4, 0, 1), (0, 3, 5), (2, 0, 2), (2, 3, 3), (3, 4, 2), (1, 4, 6), (1, 2, 1), (3, 2, 1), (4, 3   , 4)]

N = 5
distances = [[float('inf')] * N for _ in range(N)]

for i in range(N):
    distances[i][i] = 0

for x, y, v in edges:
    distances[x][y] = v

for i in range(N):
    for j in range(N):
        for k in range(N):
            if i == j or i == k or j == k:
                continue
                
            distances[j][k] = min(distances[j][k], distances[j][i] + distances[i][k])

for x in distances:
    print(x)