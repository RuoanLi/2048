# 🎮 2048

**🌐 Language:** **English** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

A tiny terminal version of the classic **2048** sliding-tile puzzle, written in pure Python — no dependencies. 🐍

---

## ✨ Highlights

- 🧩 Classic 4×4 gameplay: slide, merge, chase **2048**.
- 🪄 **One move, four directions.** Only "slide left" is implemented; up / down / right are built from `transpose` + `reverse`, so there's no duplicated merge logic.
- 🎯 Zero dependencies — just the Python standard library.
- 🏆 Win at 2048 and keep playing for bigger numbers.

## 🚀 Run it

```bash
python3 game.py
```

## 🕹️ Controls

| Key | Action |
| :-: | :----- |
| `w` | ⬆️ Up |
| `s` | ⬇️ Down |
| `a` | ⬅️ Left |
| `d` | ➡️ Right |
| `q` | 👋 Quit |

Press a key, then **Enter**. Equal neighbouring tiles merge and add to your ⭐ score.

## 💡 The core trick

Instead of writing merge logic four times, we write it **once** (slide left) and reshape the board around it:

| Direction | How it's built |
| :-------- | :------------- |
| ⬅️ Left  | `merge_row_left` |
| ➡️ Right | reverse → merge → reverse |
| ⬆️ Up    | transpose → merge → transpose |
| ⬇️ Down  | transpose → reverse → merge → reverse → transpose |

📚 See [STUDY_NOTES.md](STUDY_NOTES.md) for the full write-up of what I learned.

## 📂 Project layout

```
2048/
├── game.py         # the game
├── STUDY_NOTES.md  # my learning notes
└── README.md       # this file (+ zh-CN / ja)
```

## 📝 License

MIT — do whatever you like. 🎉
