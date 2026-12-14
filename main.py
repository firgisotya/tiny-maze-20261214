import os
import sys
from collections import deque

entry, = os.scandir('/input')
sys.stdout = open('/output/' + entry.name[:-2] + 'out', 'w')
for maze in open(entry).read().split(' ')[1:]:
        step = int(maze.split()[0]) + 1
        dist = [-(ch in '.S') for ch in maze] + [0] * step
        start = maze.find('E')
        dist[start] = 0
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for nxt in node + 1, node - 1, node + step, node - step:
                if dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[maze.find('S')])
