# Verification and scope

## Portfolio review

The six suites below ran on **29 November 2026** with CPython 3.12.14 on Linux, using [source commit `7acf37e`](https://github.com/ARMAN-KADIWAL/python-deep-dive/commit/7acf37ea2f2e9718a0670581a8760ae2440c9df2). Run each command from the linked lab directory. Install `pytest` for Lab 94 and the capstone requirements plus `pytest-cov>=6,<7` for the coverage check.

| Lab | Command | Result |
| --- | --- | --- |
| [74 · Sorting](../Lab%2074/) | `python -m unittest discover -v -p "test_*.py"` | 21 passed |
| [82 · Multi-client TCP](../Lab%2082/) | `python -m unittest -v test_lab82` | 6 passed |
| [84 · REST API](../Lab%2084/) | `python test_restful_api.py` | 1 passed |
| [94 · Inventory](../Lab%2094/) | `python -m pytest -q` | 10 passed |
| [99 · Typed sales processor](../Lab%2099/) | `python -m unittest discover -s tests -v` | 6 passed |
| [100 · Task manager](../Lab%20100/) | `python -m pytest tests/ -q --cov=src --cov-report=term-missing --cov-fail-under=81` | 11 passed, 97.58% line coverage |

All 55 tests passed. The capstone reported five SQLAlchemy deprecation warnings for the legacy query method. Its three uncovered source lines start the development server. The local dashboard screenshot in the capstone guide uses a demo account and sample tasks.

In a separate check on the same interpreter, [Lab 2](../Lab%202/README.md) passed syntax validation and produced the 15 expected output lines. The boolean type display and the separate `ValueError` example also matched the exercise.

## Inventory

The [catalog](../catalog/README.md) covers 95 lab folders across 12 topics. Lab 2 and Lab 6 each have their own exercise on variables and types. The Labs 6–100 sequence skips 30. Each catalog entry links to a lab guide and a source file, notebook or template directory.

## Recorded automated checks

### Labs 64, 83–90, 92, 98–100

The [GitHub Actions run](https://github.com/ARMAN-KADIWAL/python-deep-dive/actions/runs/46041721824) passed on 27 November 2026 using Python 3.12.16 on Linux at [commit `b0d2d11`](https://github.com/ARMAN-KADIWAL/python-deep-dive/commit/b0d2d118a0bfad9853d772ccd468c80af0b781f6).

| Check | Recorded result |
| --- | --- |
| Syntax | 88 Python files passed. |
| Selected functional checks | Offline HTTP fixtures, loopback REST CRUD, data analysis, regex, logging, CLI, refactoring and the typed sales project passed. |
| Static typing | mypy passed on seven files in Lab 98 and seven in Lab 99. |
| Typed sales processor | Six unit tests passed. |
| Task manager | Eleven tests passed with five warnings. Coverage was 121 of 124 statements, or 97.58%. The enforced minimum was 81%. |

### Labs 75–82

The [original JSON report](verification/labs75-82-verification.json) records commands, results, source hashes, timings and log paths. Individual labs also include their raw logs. [Example TCP server test log](../Lab%2082/verification/unittest.log) · [Commands for reproducing the checks](../tools/README.md).

### Other evidence

- Object-oriented Python has proof records for [Lab 42](../Lab%2042/PROOF.md), [Lab 43](../Lab%2043/PROOF.md), [Lab 44](../Lab%2044/PROOF.md), [Lab 45](../Lab%2045/PROOF.md) and [Lab 46](../Lab%2046/PROOF.md).
- The file handling and visualization labs include [JSON examples and proof](../Lab%2056/proof/) and a [gallery of 17 chart, report and data exports](../Lab%2063/proof/README.md).

## Limits

Each result applies to the code and environment identified above. Some lab guides document reconstructed sections where the supplied handout ended, and the debugging exercises include deliberate errors. Lab 97’s native JIT comparison requires a suitable CPython build and remains unverified in the original lab environment. The capstone evidence covers a local application.
