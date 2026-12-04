"""动手 6（挑战加分）：随机可解地图生成 + 多障碍密度批量压测

对应 lab-task.md「挑战加分」：
  - 带随机种子生成可解地图（起点/终点固定为对角，保证可达）。
  - 在 10% / 25% / 35% 三种障碍密度下，对 BFS / Dijkstra / A* 做批量压测，
    输出每种密度的平均步数 / 总代价 / 扩展节点数 / 耗时。
"""
import random

from planners_core import AStarPlanner, BFSPlanner, DijkstraPlanner, GridMap


def gen_solvable_map(size, density, seed, start, goal):
    """带种子随机生成地图，若不可达则自动重试（换下一批随机数）。"""
    rng = random.Random(seed)
    while True:
        rows = []
        for r in range(size):
            line = []
            for c in range(size):
                if (r, c) == start or (r, c) == goal:
                    line.append(".")
                elif rng.random() < density:
                    line.append("#")
                else:
                    line.append(".")
            rows.append("".join(line))
        if BFSPlanner().plan(GridMap(rows), start, goal).found:
            return rows


def benchmark(size, density, seeds, start, goal):
    planners = [
        BFSPlanner(),
        DijkstraPlanner(),
        AStarPlanner(weight=1.0, name="A*(Manhattan)"),
    ]
    # 每算法每指标累积和
    agg = {p.name: {"steps": 0, "cost": 0.0, "expanded": 0, "ms": 0.0} for p in planners}
    n = len(seeds)
    for seed in seeds:
        gmap = GridMap(gen_solvable_map(size, density, seed, start, goal))
        for p in planners:
            res = p.plan(gmap, start, goal)
            a = agg[p.name]
            a["steps"] += res.steps
            a["cost"] += res.cost
            a["expanded"] += res.expanded_count
            a["ms"] += res.elapsed_ms
    return {name: {k: v / n for k, v in a.items()} for name, a in agg.items()}


def main():
    size = 15
    start, goal = (0, 0), (14, 14)
    seeds = list(range(1, 6))  # 每个密度跑 5 个种子取平均
    densities = [0.10, 0.25, 0.35]

    for density in densities:
        data = benchmark(size, density, seeds, start, goal)
        print(f"\n### 障碍密度 {int(density * 100)}%（{len(seeds)} 个随机种子取平均）")
        print("| 算法 | 平均步数 | 平均总代价 | 平均扩展节点 | 平均耗时 (ms) |")
        print("| --- | --- | --- | --- | --- |")
        for name in ["BFS", "Dijkstra", "A*(Manhattan)"]:
            d = data[name]
            print(f"| {name} | {d['steps']:.1f} | {d['cost']:.1f} | {d['expanded']:.1f} | {d['ms']:.3f} |")


if __name__ == "__main__":
    main()
