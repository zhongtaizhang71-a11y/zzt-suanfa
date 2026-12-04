"""第 13 周产出：至少 20 条中英文测试指令集（一键验证）"""
from parser_core import build_default_parser

# (输入文本, 期望 action, 期望 target) —— 有效指令，覆盖全部 10 类动作
VALID_CASES = [
    # 中文（10 类动作各一条）
    ("打开宝箱", "open", "宝箱"),
    ("使用红色药水", "use_item", "红色药水"),
    ("攻击史莱姆", "attack", "史莱姆"),
    ("捡起金币", "pickup", "金币"),
    ("施法火球术", "cast", "火球术"),
    ("装备铁剑", "equip", "铁剑"),
    ("查看背包", "look", "背包"),
    ("移动北方", "move", "北方"),
    ("丢弃破剑", "drop", "破剑"),
    ("逃跑", "flee", ""),
    # 中文带空格（中英混合风格）
    ("攻击 史莱姆", "attack", "史莱姆"),
    # 英文（覆盖 use / open / attack / pickup / cast / equip / look / go / drop / flee）
    ("use red potion", "use_item", "red potion"),
    ("use blue potion", "use_item", "blue potion"),
    ("open chest", "open", "chest"),
    ("attack slime", "attack", "slime"),
    ("pickup key", "pickup", "key"),
    ("cast fireball", "cast", "fireball"),
    ("equip shield", "equip", "shield"),
    ("look map", "look", "map"),
    ("go north", "move", "north"),
    ("drop old sword", "drop", "old sword"),
    ("flee", "flee", ""),
]

# 无效指令（应安全返回 valid=False，绝不崩溃）
INVALID_CASES = ["", "   ", "飞向月球", "，。！？"]


def main():
    parser = build_default_parser()
    total = len(VALID_CASES) + len(INVALID_CASES)
    passed = 0

    print(f"=== 有效指令集（{len(VALID_CASES)} 条）===")
    for text, exp_action, exp_target in VALID_CASES:
        c = parser.parse(text)
        ok = c.valid and c.action == exp_action and c.target == exp_target
        print(f"[{'PASS' if ok else 'FAIL'}] '{text}' -> action={c.action}, target={c.target!r}")
        if ok:
            passed += 1

    print(f"\n=== 无效指令集（{len(INVALID_CASES)} 条）===")
    for text in INVALID_CASES:
        c = parser.parse(text)
        ok = not c.valid
        print(f"[{'PASS' if ok else 'FAIL'}] '{text}' -> valid={c.valid}")
        if ok:
            passed += 1

    print("-" * 52)
    if passed == total:
        print(f"ALL {passed}/{total} CASES PASSED! 测试指令集共 {total} 条（中英文有效指令 {len(VALID_CASES)} 条 ≥ 20）。")
    else:
        raise SystemExit(f"{total - passed} case(s) failed.")


if __name__ == "__main__":
    main()
