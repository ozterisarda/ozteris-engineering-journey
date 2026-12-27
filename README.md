# Engineering Foundations

I use this repository to document how I learn programming and mathematics through Python. The work follows two tracks: exercises from Eric Matthes' *Python Crash Course* and mathematical experiments inspired by 3Blue1Brown.

## Selected work

| Topic | What to look for |
| --- | --- |
| [Object-oriented Python](python/2026.03.25/exercises/classes_ex9.py) | How an electric car delegates range estimates and upgrades to a battery class. |
| [Linear transformations](mathematics/2026.04.29/notes/linear_algebra_n2.py) | Plotting vectors before and after a transformation and comparing the determinants of matrix products. |
| [Change of basis](mathematics/2026.05.06/notes/linear_algebra_n4.py) | Expressing the same vector in different coordinate systems. |
| [Descriptive statistics](mathematics/2026.05.11/notes/statistics_n2.py) | Exploring the mean and median of a sample in Python. |

## Browse by subject

- [Python](python/) covers data structures, control flow, functions, modules, classes and file handling.
- [Mathematics](mathematics/) covers linear algebra, calculus and statistics using NumPy and Matplotlib.

Each folder named `YYYY.MM.DD` records a study session. I keep notes alongside the code, mostly in Turkish. Some files contain several independent examples in triple-quoted blocks, so running the file only executes the active example.

## Run an example

From the repository root, run the battery exercise with Python 3. It uses only the standard library.

```bash
python python/2026.03.25/exercises/classes_ex9.py
```

Expected output

```text
Battery upgraded.
Long range
```

For the mathematics examples, install NumPy and Matplotlib in your Python environment.

```bash
python -m pip install numpy matplotlib
```
