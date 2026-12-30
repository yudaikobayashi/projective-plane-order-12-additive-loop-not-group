# Programs

Small check programs and their recorded outputs, grouped by the note they belong to. They were written by AI (Claude, Anthropic) in December 2026 and are published as they were used, with file paths made relative. Licence: MIT (`LICENSE` in this folder).

Each program states its usage in its first lines. Most are plain Python 3 with `numpy`; some need `scipy` (LP with HiGHS), `sympy`, `mpmath`, `python-flint`, `python-sat` (PySAT) or `ortools` (CP-SAT). C/C++ files are compiled with any C compiler (`gcc -O2 file.c -o file`). Outputs (`*.out`, `*.txt`, `*.log`, `*.json`) are the ones recorded at the time; they were not all regenerated for this collection.

| folder | note | contents |
|---|---|---|
| `order12-size/` | [order-12-codes-and-scale](../notes/order-12-codes-and-scale.md) | hyperoval extension model (`hoext.py`), block counts (`blk.cpp`), LP for the weight distribution (`lpx.py`, `lpmin.py`), ranks (`rankblk.py`) |
| `z4-codes/` | [order-12-codes-and-scale](../notes/order-12-codes-and-scale.md) | Z/4 Gleason-type computation, Molien series, dimension counts |
| `zero-one/` | [zero-one-property-and-the-order-12-nets](../notes/zero-one-property-and-the-order-12-nets.md) | difference-matrix and McKay-type counts, Witt carries |
| `order10-local-models/` | [order-10-and-the-plateau](../notes/order-10-and-the-plateau.md) | weight-15 case of order 10 with local random models (`w15*.py`), hyperoval tree of order 8 (`ho8.py`) |
| `plateau-order8/` | [order-10-and-the-plateau](../notes/order-10-and-the-plateau.md) | trees of abstract hyperovals of order 8 (`tree8.py`, then `full8*.py`, `grp8.py`), Desargues closure rates in the planes of order 9 (`rates9*.py`, `ostrom9.py`, `agree9.py`), `hall16.py`, `quad8.py` |
| `linear-spaces-and-mod-m/` | [glynn-counts-and-modular-planes](../notes/glynn-counts-and-modular-planes.md) | Glynn's recursion on all linear spaces up to 9 points (`glynn.py`), LP (`lp.py`), arc polynomials, planes modulo m (`modular.py`) |
| `even-order-and-other-entrances/` | [even-order-forcing-and-other-entrances](../notes/even-order-forcing-and-other-entrances.md) | real MUBs in dimension 4, small permutation checks |
| `multiclass/` | [zero-one-property-and-the-order-12-nets](../notes/zero-one-property-and-the-order-12-nets.md) | `orth12.py`: orthomorphisms of Z₂ × Z₆, input of `zero-one/` (copy; the other programs of that folder are in [projective-planes-moorhouse-rank-conjecture](https://github.com/yudaikobayashi/projective-planes-moorhouse-rank-conjecture/tree/main/approaches-that-did-not-work/code)) |

## Data that is not included

* Pickle files are not included; they are produced by the programs: `multiclass/orth12.py` writes `orth12.pkl` (run it in `multiclass/`), used by `zero-one/dmcount.py` and `dmpoint.py`; `zero-one/orthcount.py` writes `orth_A4.pkl` and `orth_D6.pkl`, used by `dmpoint_nonab.py`; `linear-spaces-and-mod-m/glynn.py K` writes `glynn_K.pkl` (needed by `check.py` and `lp.py`); `plateau-order8/tree8.py i` writes `tree8_i.pkl` (needed by `full8*.py`, `grp8.py`); `order10-local-models/w15.py` writes `w15_N1.pkl`.
