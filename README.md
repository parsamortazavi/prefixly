# Prefixly

A lightweight Python tool for converting numerical values between SI prefixes.

## Overview

Prefixly is a Python command-line tool that converts numerical values from one SI prefix to another.

It uses Python's built-in `decimal.Decimal` type for decimal-based arithmetic. Input validation, conversion, and result formatting are handled by separate functions.

## Features

- Convert values between supported SI prefixes.
- Support prefixes from pico (`p`) to tera (`T`), including the unprefixed base unit.
- Perform decimal-based calculations with `decimal.Decimal`.
- Validate numeric input and SI prefix symbols.
- Reject non-finite numeric values.
- Keep validation, conversion, and formatting in separate functions.
- Import the conversion functions into other Python scripts.
- Run directly from the command line.
- Require no third-party dependencies.

## Supported SI Prefixes

| Prefix | Symbol | Power of 10 |
|:--|:--:|--:|
| Pico | `p` | 10<sup>−12</sup> |
| Nano | `n` | 10<sup>−9</sup> |
| Micro | `µ` | 10<sup>−6</sup> |
| Milli | `m` | 10<sup>−3</sup> |
| Centi | `c` | 10<sup>−2</sup> |
| Deci | `d` | 10<sup>−1</sup> |
| Base unit (no prefix) | *(empty)* | 10<sup>0</sup> |
| Deca | `da` | 10<sup>1</sup> |
| Hecto | `h` | 10<sup>2</sup> |
| Kilo | `k` | 10<sup>3</sup> |
| Mega | `M` | 10<sup>6</sup> |
| Giga | `G` | 10<sup>9</sup> |
| Tera | `T` | 10<sup>12</sup> |

**Note:** Prefix symbols are case-sensitive. For example, `m` represents milli, while `M` represents mega.

## Requirements

- Python 3.9 or later
- No external Python packages

## Getting Started

Clone the repository:

```bash
git clone https://github.com/parsamortazavi/prefixly.git
cd prefixly
```

Run the program:

```bash
python prefixly.py
```

The program prompts you to enter a number, its source prefix, and its target prefix.

## Usage

The conversion functions can also be imported into another Python script:

```python
from prefixly import convert, format_result

result = convert("1", "k", "")
print(result)

formatted_result = format_result("1", "M", "k")
print(formatted_result)
```

Output:

```text
1000
1000
```

- `convert()` returns the converted value as a `Decimal`.
- `format_result()` returns the converted value as a string.

## Error Handling

The current implementation may raise:

- `decimal.InvalidOperation` if the input cannot be converted to a valid `Decimal`.
- `TypeError` if an input has an unsupported type.
- `ValueError` if the number is non-finite or a prefix is not supported.

## Project Structure

```text
prefixly/
├── prefixly.py
├── README.md
└── .gitignore
```

## Current Status

**Version:** `1.0.0`

This is the initial version of Prefixly. It includes the core SI prefix conversion functionality, input validation, result formatting, and a basic command-line interface.

## Roadmap

Possible improvements for future versions:

- Add automated unit tests.
- Expand input validation and edge-case coverage.
- Improve the internal project structure.
- Create a standard installable Python package.
- Prepare the project for potential publication on PyPI.
