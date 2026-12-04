"""动手 5：高代价沼泽 / 绕路陷阱地图 —— 复现 Dijkstra 与不同权重 A* 的最优 / 次优路径

陷阱地图设计（15×15）：
  - 中央竖列（第 7 列）是一条"沼泽捷径"：`^` 代价 5，直上直下仅 14 步，但总代价高达 66。
  - 沼泽两侧是墙 `#`，堵死"往旁边平移一步绕开"的便宜走法。
  - 真正的便宜路径是绕到第 5 列再下行（18 步、代价 18）——即"绕路陷阱"。
  结果：可采纳启发式（w≤1）与 Dijkstra 都能识破陷阱、走便宜的绕路；
        夸大启发式（w=5.0）被捷径误导，一头扎进沼泽，得到次优解。
"""
from planners_core import DijkstraPlanner, GridMap
from starter_astar_student import StudentAStarPlanner

SWAMP_CORRIDOR = "......#^#......"  # 墙(6列) 沼泽(7列) 墙(8列)

TRAP_DUNGEON = [
    ".......S.......",
    SWAMP_CORRIDOR,
    SWAMP_CORRIDOR,
    SWAMP_CORRIDOR,
    SWAMP_CORRIDOR,
    SWAMP_CORRIDOR,
    SWAMP_CORRIDOR,
    SWAMP_CORRIDOR,
    SWAMP_CORRIDOR,
    SWAMP_CORRIDOR,
    SWAMP_CORRIDOR,
    SWAMP_CORRIDOR,
    SWAMP_CORRIDOR,
    SWAMP_CORRIDOR,
    ".......G.......",
]

START, GOAL = (0, 7), (14, 7)


def main():
    gmap = GridMap(TRAP_DUNGEON)

    # 与 starter_astar_student.py L65-69 保持一致的四种配置
    results = [
        ("Dijkstra", DijkstraPlanner().plan(gmap, START, GOAL)),
        ("A* w=0.0", StudentAStarPlanner(weight=0.0).plan(gmap, START, GOAL)),
        ("A* w=1.0", StudentAStarPlanner(weight=1.0).plan(gmap, START, GOAL)),
        ("A* w=5.0", StudentAStarPlanner(weight=5.0).plan(gmap, START, GOAL)),
    ]

    print("地形图例：# 墙 | ^ 沼泽(代价5) | . 平地(代价1) | S 起点 | G 终点 | * 路径\n")
    print(gmap.render(start=START, goal=GOAL))
    print()

    for name, res in results:
        print(f"===== {name} =====")
        print(gmap.render(path=res.path, start=START, goal=GOAL))
        print(f"总代价={res.cost:.1f}  步数={res.steps}  扩展节点={res.expanded_count}")
        print()

    optimal = results[0][1].cost
    print("-" * 72)
    print(f"{'算法':<12} {'总代价':<8} {'步数':<6} {'扩展节点':<8} 结论")
    print("-" * 72)
    for name, res in results:
        if abs(res.cost - optimal) < 1e-6:
            if name == "Dijkstra":
                note = "最优（基准）"
            else:
                note = "最优，且扩展更少"
        else:
            note = "被沼泽陷阱误导 → 次优解"
        print(f"{name:<12} {res.cost:<8.1f} {res.steps:<6d} {res.expanded_count:<8d} {note}")


if __name__ == "__main__":
    main()
