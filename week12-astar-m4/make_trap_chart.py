"""生成 demo_05_swamp_trap.png：可视化陷阱地图与四种算法的路径/扩展节点对比图"""
from PIL import Image, ImageDraw, ImageFont

from planners_core import DijkstraPlanner, GridMap
from starter_astar_student import StudentAStarPlanner
from demo_05_swamp_trap import TRAP_DUNGEON, START, GOAL

# ---------- 字体（优先支持中文的 CJK 字体） ----------
FONT_CANDIDATES = [
    "C:/Windows/Fonts/msyh.ttc",
    "C:/Windows/Fonts/simhei.ttf",
    "C:/Windows/Fonts/simsun.ttc",
    "C:/Windows/Fonts/arial.ttf",
]


def load_font(size):
    for p in FONT_CANDIDATES:
        try:
            return ImageFont.truetype(p, size)
        except Exception:
            continue
    return ImageFont.load_default()


# ---------- 颜色 ----------
C_FLAT = (245, 245, 245)
C_SWAMP = (93, 168, 220)
C_WALL = (55, 55, 55)
C_START = (46, 160, 88)
C_GOAL = (216, 68, 68)
C_VISITED = (255, 240, 190)
C_GRID = (205, 205, 205)

ALGOS = [
    ("Dijkstra", (232, 138, 24)),
    ("A* w=0.0", (120, 82, 180)),
    ("A* w=1.0", (224, 58, 142)),
    ("A* w=5.0", (34, 130, 182)),
]

CELL = 30
N = 15
PANEL = N * CELL
MARGIN_L = 70
MARGIN_T = 90
GAP_X = 60
GAP_Y = 90
CAP_H = 44

# 两列地图面板
COLS_X = [MARGIN_L, MARGIN_L + PANEL + GAP_X]
ROWS_Y = [MARGIN_T, MARGIN_T + PANEL + CAP_H + GAP_Y]

LEGEND_H = 110
BAR_H = 260
IMG_W = COLS_X[1] + PANEL + MARGIN_L
IMG_H = ROWS_Y[1] + PANEL + CAP_H + 40 + LEGEND_H + BAR_H

img = Image.new("RGB", (IMG_W, IMG_H), "white")
d = ImageDraw.Draw(img)


def text(x, y, s, size, fill=(30, 30, 30), anchor=None):
    d.text((x, y), s, font=load_font(size), fill=fill, anchor=anchor)


def draw_map_panel(x0, y0, grid, start, goal, path, visited, path_color):
    path_set = set(path or [])
    vis_set = set(visited or [])
    for r in range(N):
        for c in range(N):
            x = x0 + c * CELL
            y = y0 + r * CELL
            ch = grid[r][c]
            p = (r, c)
            if p == start:
                fill = C_START
            elif p == goal:
                fill = C_GOAL
            elif p in path_set:
                fill = path_color
            elif p in vis_set and ch != "#":
                fill = C_VISITED
            elif ch == "^":
                fill = C_SWAMP
            elif ch == "#":
                fill = C_WALL
            else:
                fill = C_FLAT
            d.rectangle([x, y, x + CELL, y + CELL], fill=fill, outline=C_GRID, width=1)
    # 路径连线（显示走向）
    if path:
        pts = [(
            x0 + c * CELL + CELL // 2,
            y0 + r * CELL + CELL // 2,
        ) for (r, c) in path]
        darker = tuple(max(0, v - 70) for v in path_color)
        d.line(pts, fill=darker, width=4, joint="curve")
    # 起点/终点文字
    cx = x0 + start[1] * CELL + CELL // 2
    cy = y0 + start[0] * CELL + CELL // 2
    text(cx, cy, "S", 16, fill="white", anchor="mm")
    cx = x0 + goal[1] * CELL + CELL // 2
    cy = y0 + goal[0] * CELL + CELL // 2
    text(cx, cy, "G", 16, fill="white", anchor="mm")


# ---------- 计算四种结果 ----------
gmap = GridMap(TRAP_DUNGEON)
results = [
    (name, color, DijkstraPlanner().plan(gmap, START, GOAL) if name == "Dijkstra"
     else StudentAStarPlanner(weight=float(name.split("=")[1])).plan(gmap, START, GOAL))
    for name, color in ALGOS
]

# ---------- 标题 ----------
text(IMG_W // 2, 36, "沼泽捷径 / 绕路陷阱地图：Dijkstra 与不同权重 A* 的路径对比",
     30, anchor="mm")

# ---------- 面板 ----------
for idx, (name, color, res) in enumerate(results):
    col = idx % 2
    row = idx // 2
    x0 = COLS_X[col]
    y0 = ROWS_Y[row]
    draw_map_panel(x0, y0, gmap.grid, START, GOAL, res.path, res.visited_order, color)
    title = f"{name}   代价={res.cost:.0f}  步数={res.steps}  扩展={res.expanded_count}"
    text(x0 + PANEL // 2, y0 + PANEL + 18, title, 20, fill=color, anchor="mm")

# ---------- 图例 ----------
ly = ROWS_Y[1] + PANEL + CAP_H + 30
legend_items = [
    (C_FLAT, "平地 ."),
    (C_SWAMP, "沼泽 ^ (代价5)"),
    (C_WALL, "墙 #"),
    (C_START, "起点 S"),
    (C_GOAL, "终点 G"),
    (C_VISITED, "已访问"),
]
lx = MARGIN_L
for color, label in legend_items:
    d.rectangle([lx, ly, lx + 22, ly + 22], fill=color, outline=C_GRID)
    text(lx + 30, ly + 1, label, 18)
    lx += 210
ly2 = ly + 40
lx = MARGIN_L
text(lx, ly2, "路径：", 18)
lx += 70
for name, color in ALGOS:
    d.rectangle([lx, ly2, lx + 30, ly2 + 12], fill=color)
    text(lx + 38, ly2 - 4, name, 18)
    lx += 170

# ---------- 代价对比条形图 ----------
by = ly2 + 50
bw = PANEL * 2 + GAP_X
text(MARGIN_L, by, "总代价对比（最优 = 18，w=5.0 被陷阱误导）", 20)
by += 36
max_cost = max(r[2].cost for r in results)
bar_h_max = 130
bar_w = 70
gap = (bw - bar_w * 4) / 5
bx = MARGIN_L + gap
for name, color, res in results:
    h = int(bar_h_max * res.cost / max_cost)
    d.rectangle([bx, by + bar_h_max - h, bx + bar_w, by + bar_h_max], fill=color)
    text(bx + bar_w // 2, by + bar_h_max - h - 24, f"{res.cost:.0f}", 18, fill=color, anchor="mm")
    text(bx + bar_w // 2, by + bar_h_max + 8, name, 16, anchor="mm")
    bx += bar_w + gap

img.save("demo_05_swamp_trap.png")
print("saved demo_05_swamp_trap.png", IMG_W, "x", IMG_H)
