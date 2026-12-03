"""自写变式：费用放在中间两列，逼 Dijkstra 先下再上。

预测：(0,1)与(0,2)各7费。走上方直线 7+7+1=15；
       走下方 1+1+1+1+1=5。所以最优代价应为5、路径6点、不经过(0,1)。
"""
from provided import GridGraph, EventRecorder, path_cost
from practice import dijkstra_path

def test_my_variant():
    graph = GridGraph(4, 2, weights={(0, 1): 7, (0, 2): 7})
    start, goal = (0, 0), (0, 3)
    rec = EventRecorder()
    result = dijkstra_path(graph, start, goal, rec)
    assert result.found, f'应可达，你的是{result}'
    assert result.cost == 5, f'应报5点，你的是{result.cost}'
    assert path_cost(graph, result.path) == 5, f'路径重算应5点，你的是{result.path}'
    assert result.path == ((0, 0), (1, 0), (1, 1), (1, 2), (1, 3), (0, 3)), f'应贴底绕行，你的是{result.path}'
    assert (0, 1) not in result.path, '不应踩高价格(0,1)'
