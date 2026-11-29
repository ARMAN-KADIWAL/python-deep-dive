# Lab 2 — Working with Variables and Data Types

## Learning objectives

- Create and print integers, floats, strings and booleans.
- Inspect types using `type()`.
- Convert values with `float()`, `str()` and `int()`.
- Observe the expected ValueError when converting nonnumeric text.

## Run

The supplied exercise targets Ubuntu 24.04 and Python 3.12. Only the standard library is used. From this lab directory:

```bash
python3 -m venv venv
source venv/bin/activate
python3 vars_types.py
python3 vars_types.py | grep -q "<class 'bool'>" && echo "bool type found"
```

To demonstrate an expected failure separately:

```bash
python3 -c 'int("abc")'
```

## Verification

The consolidated script passed Python syntax checking and all 15 expected output lines matched in an isolated Python 3.13.5 environment. The boolean check and expected ValueError were also verified. Original Ubuntu 24.04/Python 3.12 lab execution has not been verified.

This is the newly supplied Lab 2 numbering, which overlaps with the existing [Lab 6](../Lab%206/). The original Lab 6 and the rest of the established Labs 6–100 collection are retained unchanged.
