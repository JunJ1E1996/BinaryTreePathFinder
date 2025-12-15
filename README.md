# Binary Tree Path Finder

## 專案簡介

本專案示範如何在**以陣列表示的 Binary Tree** 中，計算任意兩個節點之間的移動路徑。

移動方向僅包含三種：

* `上`：移動到 parent
* `左`：移動到 left child
* `右`：移動到 right child

支援使用者輸入config，提升程式彈性

---

## 專案結構

```text
binary_tree_path/
├── src/
│   ├── __init__.py
│   ├── tree.py          # BinaryTree 資料結構與 index 計算
│   └── path_finder.py   # 節點路徑搜尋邏輯
├── tests/
│   ├── __init__.py
│   └── test_path.py     # 單元測試
├── README.md
└── main.py              # 主程式
```

---

## Binary Tree 表示方式

本專案使用 **array-based binary tree**，節點關係如下：

* parent index：`(i - 1) // 2`
* left child：`2 * i + 1`
* right child：`2 * i + 2`

輸入字串範例：

```text
"A,B,C,,D,E,F,,,,,,,G"
```

說明：

* 以 `,` 分隔
* 空字串（`""`）代表該 index 沒有節點

---

## 核心設計

### 1. BinaryTree（src/tree.py）

職責：

* 負責解析原始字串
* 建立節點 -> index 對照表
* 提供 index 計算相關方法

---

### 2. PathFinder（src/path_finder.py）

職責：

* 根據 BinaryTree，計算任意兩節點間的移動路徑

演算法流程：

1. 自 start 節點一路向上走到 root，收集所有祖先
2. 自 end 節點向上走，第一個命中的祖先即為 LCA
3. start -> LCA：全部為上
4. LCA -> end：根據 index 推導左/右，最後反轉方向

---

## 使用方式
```bash
python main.py
```
---

## 時間與空間複雜度分析

### 初始化

* 建立 index map：`O(n)`

### 單次查詢（find_path）

* 向上走訪最多樹高 `h`
* LCA 搜尋：`O(h)`
* 路徑建構：`O(h)`

**總時間複雜度：`O(h)`**
在題目限制（樹深度 ≤ 10）下，可視為近似 `O(1)`。

### 空間複雜度

* ancestors set：`O(h)`
* path list：`O(h)`

---

## 測試（Testing）

本專案使用 `pytest` 進行單元測試。

### 執行測試

```bash
pytest
```

### 測試涵蓋案例

* 一般節點 -> 節點
* Root -> Leaf
* 相同節點（零移動）

測試結果：

```text
tests/test_path.py::test_basic_path PASSED
tests/test_path.py::test_same_node PASSED
tests/test_path.py::test_root_to_leaf PASSED
```
