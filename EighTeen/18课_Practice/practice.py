"""只修改标有TODO的 priority 和 relax；其余搜索骨架已经提供。"""
from provided import search


def priority(g, h):
    return g+h

def relax(g, parent, u, v, edge_cost):
    candidate = g[u] + edge_cost        # 经 起点到u再到v的候选花费
    if candidate < g[v]:                # 严格更小才更新（同价不改来路）
        g[v] = candidate                # 同步改累计
        parent[v] = u                   # 同步改来路
        return True
    return False


def dijkstra(graph, start, goal):
    """完整搜索入口：不使用目标估计。"""
    return search(graph, start, goal, {}, priority, relax)


def astar(graph, start, goal, heuristic):
    """完整搜索入口：优先处理 f=g+h 小的候选。"""
    return search(graph, start, goal, heuristic, priority, relax)
