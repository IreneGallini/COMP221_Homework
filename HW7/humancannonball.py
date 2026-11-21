import heapq
import math
import sys

RUN_SPEED = 5.0      # meters per second
CANNON_DIST = 50.0   # meters per launch
CANNON_TIME = 2.0    # seconds per launch


def edge_time(dist, from_cannon):
    """Time to travel dist meters from a node

    From the start, the only option is running
    From a cannon, take the faster of:
      - running the whole way, or
      - launching (2 s, lands 50 m away), then running the remaining
        |dist - 50| meters. The absolute value covers both falling short
        and overshooting (running back).
    """
    run = dist / RUN_SPEED
    if not from_cannon:
        return run
    cannon = CANNON_TIME + abs(dist - CANNON_DIST) / RUN_SPEED
    return min(run, cannon)


def dijkstra(points, n_cannons):
    """Shortest time from node 0 (start) to node n_cannons + 1 (target).

    The graph is complete, so edge weights are computed on the fly
    instead of storing an adjacency matrix.
    """
    num_nodes = len(points)
    target = num_nodes - 1

    dist = [math.inf] * num_nodes   # best known time to each node
    visited = [False] * num_nodes   # finalized nodes
    dist[0] = 0.0
    pq = [(0.0, 0)]                 # min heap of (time, node)

    while pq:
        d, u = heapq.heappop(pq)
        if visited[u]:
            continue                # stale entry 
        visited[u] = True
        if u == target:
            break

        from_cannon = 1 <= u <= n_cannons
        ux, uy = points[u]
        for v in range(1, num_nodes):   # never need to go back to start
            if visited[v]:
                continue
            vx, vy = points[v]
            w = edge_time(math.hypot(vx - ux, vy - uy), from_cannon)
            if d + w < dist[v]:
                dist[v] = d + w
                heapq.heappush(pq, (dist[v], v))

    return dist[target]


def main():
    if len(sys.argv) > 1:
        with open(sys.argv[1]) as f:
            data = f.read().split()
    else:
        data = sys.stdin.read().split()

    vals = iter(data)
    start = (float(next(vals)), float(next(vals)))
    target = (float(next(vals)), float(next(vals)))
    n = int(next(vals))
    cannons = [(float(next(vals)), float(next(vals))) for _ in range(n)]

    points = [start] + cannons + [target]
    print(f"{dijkstra(points, n):.6f}")


if __name__ == "__main__":
    main()