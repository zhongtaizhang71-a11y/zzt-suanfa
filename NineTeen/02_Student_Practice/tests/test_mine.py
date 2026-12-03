import pytest
from provided import GridGraph
from practice import bfs_path

def test_my_variant():
    graph = GridGraph(4, 3, blocked={(1, 1), (1, 2)})
    result = bfs_path(graph, (0, 0), (2, 3))
    assert result.found
    assert result.cost == 5
    assert result.path[0] == (0, 0)
    assert result.path[-1] == (2, 3)
