# 第 13 周 M5 玩家指令解析器（HeroDungeon）
## 核心设计

### 1. CommandRegistry —— 哈希表精确映射

`register(keyword, action, priority)` 注册关键词，`match(keyword)` 做 O(1) 精确查找。中英文关键词各占一条，共享同一个 `action`。

已注册 **10 类地牢指令 / 25 条关键词模板**：

| action | 中文关键词 | 英文关键词 | priority |
| --- | --- | --- | --- |
| use_item | 使用、喝下 | use | 10 |
| cast | 施法 | cast | 9 |
| equip | 装备 | equip | 8 |
| pickup | 捡起、拾取 | pickup | 7 |
| open | 打开 | open | 6 |
| attack | 攻击、打击 | attack | 5 |
| look | 查看 | look | 4 |
| move | 移动、前往 | go | 3 |
| drop | 丢弃 | drop | 2 |
| flee | 逃跑、撤退 | flee | 1 |

`priority` 越大越先执行（如"使用药水"保命动作排在最前）。

### 2. Trie —— 前缀树自动补全

- `insert(word)`：按字符逐层插入，公共前缀复用节点，末尾打 `is_end=True`。
- `starts_with(prefix)`：判断是否存在该前缀。
- `autocomplete(prefix, limit=5)`：定位到前缀末尾节点，DFS 收集完整单词。

查询复杂度 O(L)（L 为前缀长度），与词表规模无关。

### 3. CommandParser —— 中英文混合解析

解析流程：

1. `normalize()` 去除首尾空格、常见中英文标点，转小写。
2. 英文指令按空格切分，取第一个词精确查哈希表。
3. 中文无空格指令取**前 2 个字**精确查哈希表。
4. 未命中 → 返回 `valid=False` + Trie 补全建议，**绝不抛异常**。

### 4. GreedyScheduler —— 贪心调度

按 `priority` 从高到低排序执行，高优先级指令（保命/关键动作）优先。

## 测试指令集（≥20 条）

运行 `test_command_set.py`，覆盖全部 10 类动作的中英文指令，共 26 条（22 有效 + 4 无效），逐条校验 action / target / valid。

```text
ALL 26/26 CASES PASSED! 测试指令集共 26 条（中英文有效指令 22 条 ≥ 20）。
```

## 性能压测结果

运行 `demo_03_brute_vs_trie_bench.py`，每组词表各查询 500 次：

| 词表规模 | 暴力扫描 500 次 (ms) | Trie 查询 500 次 (ms) | 加速比 |
| --- | --- | --- | --- |
| 1,000 | 40.402 | 3.445 | 11.7x |
| 5,000 | 205.899 | 4.480 | 46.0x |
| 10,000 | 374.016 | 3.622 | 103.3x |

> 结论：词表越大，Trie 相对暴力 O(N·L) 的加速越明显——Trie 耗时基本不随词表增长。

## 自测结果

运行 `test_week13_selfcheck.py`：

```text
[PASS] 1. 5 条中英文有效指令全部解析成功
[PASS] 2. 3 条无效/空白输入安全返回 valid=False
[PASS] 3. 中文前缀 '打' 自动补全返回候选
[PASS] 4. 英文前缀 'use' 自动补全返回候选
[PASS] 5. 不存在的前缀安全返回空列表
[PASS] 6. 贪心调度将高优先级 '使用红色药水' 排在首位
----------------------------------------------------
ALL 6 CHECKS PASSED! Ready for Week 13 Check.
```

## 高频 Bug 自查

- **查不到指令**：确认先调用 `normalize()` 清理空格、标点并转小写。
- **补全返回空列表**：检查 `Trie.insert()` 末尾是否漏写 `node.is_end = True`。
- **中英文切分错位**：英文按空格切分取首词；无空格中文取前 2 个字查哈希表。
- **空输入崩溃**：空串 / 未识别动词应返回 `valid=False` + 补全建议，不要抛异常。
