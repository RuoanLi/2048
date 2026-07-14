# 📚 Study Notes — building 2048

**🌐 Language:** English · 简体中文 · 日本語 *(all three below)*

---

## 🇬🇧 English

### 🪄 The big lesson

> Using **transpose** (upside-down / row↔column swap) and **reverse** (mirror), I can turn *every* direction into a single "slide left" move — so I don't have to write separate merge code for each direction. Less code, fewer bugs, easier to read.

### How each direction is built

| Direction | Transform in → slide left → transform back |
| :-------- | :----------------------------------------- |
| ⬅️ Left  | just `merge_row_left` |
| ➡️ Right | `reverse` → merge → `reverse` |
| ⬆️ Up    | `transpose` → merge → `transpose` |
| ⬇️ Down  | `transpose` → `reverse` → merge → `reverse` → `transpose` |

### 🧠 Helpers to remember

- `zip(*board)` unpacks each row and re-pairs them column-by-column → that's a **transpose**.
- `row[::-1]` reverses a row → mirror the board horizontally.
- Only call `spawn()` a new tile **when the board actually changed** — otherwise an illegal move would still add tiles.

---

## 🇨🇳 简体中文

### 🪄 最大的收获

> 用**转置**（上下颠倒 / 行列互换）和**翻转**（镜像），我可以把*每一个*方向都变成同一个「向左滑动」的动作 —— 这样就不用为每个方向单独写合并逻辑。代码更少、bug 更少、也更好读。

### 每个方向怎么拼出来

| 方向 | 变形进 → 向左滑 → 变形回 |
| :-------- | :----------------------------------------- |
| ⬅️ 左 | 直接 `merge_row_left` |
| ➡️ 右 | `reverse` → 合并 → `reverse` |
| ⬆️ 上 | `transpose` → 合并 → `transpose` |
| ⬇️ 下 | `transpose` → `reverse` → 合并 → `reverse` → `transpose` |

### 🧠 要记住的小工具

- `zip(*board)` 把每一行拆开，再按列重新配对 → 就是**转置**。
- `row[::-1]` 翻转一行 → 把棋盘水平镜像。
- 只有在**棋盘真的发生变化**时才 `spawn()` 新方块 —— 否则一次无效移动也会凭空多出方块。

---

## 🇯🇵 日本語

### 🪄 いちばんの学び

> **転置**（上下反転 / 行と列の入れ替え）と**反転**（ミラー）を使えば、*すべての*方向を 1 つの「左スライド」に変換できる —— だから方向ごとに合体ロジックを別々に書く必要がない。コードは少なく、バグも減り、読みやすい。

### 各方向の組み立て方

| 方向 | 変形して入る → 左スライド → 変形して戻す |
| :-------- | :----------------------------------------- |
| ⬅️ 左 | そのまま `merge_row_left` |
| ➡️ 右 | `reverse` → 合体 → `reverse` |
| ⬆️ 上 | `transpose` → 合体 → `transpose` |
| ⬇️ 下 | `transpose` → `reverse` → 合体 → `reverse` → `transpose` |

### 🧠 覚えておくヘルパー

- `zip(*board)` は各行をばらして列ごとに組み直す → これが**転置**。
- `row[::-1]` は行を反転 → 盤面を水平にミラー。
- `spawn()` で新しいタイルを出すのは**盤面が実際に変化したときだけ** —— そうしないと無効な操作でもタイルが増えてしまう。
