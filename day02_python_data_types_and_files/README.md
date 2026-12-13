# Day 2 – Python Data Types to File Handling
**TopStack Data Analytics Programme** · Trainer: Shibdas Bhattacharya

Today we learn how Python stores data: from single values (int, float, str, bool, None) to collections (list, tuple, set, dict), and finally how to read and write files (text, CSV, JSON).

For every collection type we study **real cases** and ask one question: *why does THIS type fit here, and not the others?*

---

## Folder map

```
day02_python_data_types_and_files/
├── README.md                  <- you are here
├── 01_basic_types/            int, float, str, bool, None, type conversion
├── 02_list/                   basics + 3 cases (shopping cart, weekly sales, token queue)
├── 03_tuple/                  basics + 3 cases (store location, database rows, returning many values)
├── 04_set/                    basics + 3 cases (unique visitors, common customers, noisy labels)
├── 05_dict/                   basics + 3 cases (price lookup, customer record/JSON, counting)
├── 06_file_handling/          text, CSV, JSON + mini project using all 4 types
├── data/                      input files used by the code
│   ├── customers_small.csv
│   ├── orders.json
│   └── store_notes.txt
├── output/                    files your code creates are saved here
├── notebooks/
│   └── day02_python_data_types.ipynb   <- ALL code in one notebook (best for Kaggle)
└── practice/
    └── exercises.md           <- homework and quiz
```

Files are numbered, so you can read them in order: `01_...`, `02_...`

---

## How to use

**Option A – Kaggle (recommended in class)**
1. Download this repository as ZIP (green **Code** button → *Download ZIP*).
2. On Kaggle: **Create → New Notebook → File → Import Notebook** → choose `notebooks/day02_python_data_types.ipynb`.
3. **Add Input → Upload** → upload the 3 files from the `data` folder as a dataset.
4. Run the cells from top to bottom. The first cell finds the data automatically.

**Option B – Your laptop**
```bash
cd day02_python_data_types_and_files
python 02_list/02_case_shopping_cart.py
```
Every script can be run from any folder. Only Python 3 is needed (no extra install).

---

## Quick guide: which collection should I use?

| Question about your data | Use |
|---|---|
| Do I look things up by a **name / ID**? | `dict` |
| Do I only care about **unique** values, or both/either/only questions? | `set` |
| Is it a **fixed** record that must not change (location, DB row)? | `tuple` |
| Is it an **ordered** collection that keeps **changing**, with repeats allowed? | `list` |

| | list `[ ]` | tuple `( )` | set `{ }` | dict `{k: v}` |
|---|---|---|---|---|
| Keeps order | Yes | Yes | No | Yes (insertion) |
| Can change | Yes | **No** | Yes | Yes |
| Duplicates allowed | Yes | Yes | **No** | Keys: No |
| Access by | position | position | membership `in` | key |

---

## Homework
See `practice/exercises.md`. Push your solved notebook to your own GitHub repo inside `02_python/`.

Next session: **NumPy** – fast maths on lists of numbers.
