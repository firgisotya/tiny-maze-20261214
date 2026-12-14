import os
import sys
from collections import deque

for file in os.listdir('/input'):
    sys.stdout = open('/output/' + file[:-2] + 'out', 'w')
    for line in open('/input/' + file).read().split(' ')[1:]:
        n = int(line.split()[0]) + 1
        dist = [-(row in '.S') for row in line] + n * [0]
        queue = deque([line.find('E')])
        while queue:
            node = queue.popleft()
            for nxt in node - 1, node - n, node + 1, node + n:
                if dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[line.find('S')])
