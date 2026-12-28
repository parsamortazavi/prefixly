# Prefixly

A lightweight Python tool for converting numerical values between SI
prefixes.

## Overview

Prefixly is a Python command-line tool for converting numerical values
from one SI prefix to another.

It uses Python's built-in `decimal.Decimal` type for decimal-based
calculations and separates input validation, conversion, and result
formatting into dedicated functions.

## Features

-   Convert numerical values between supported SI prefixes.
-   Support SI prefixes from pico (`p`) to tera (`T`), including the
    unprefixed base unit.
-   Use `decimal.Decimal` for decimal-based arithmetic.
-   Validate numeric input and SI prefix symbols.
-   Reject non-finite numeric values.
-   Separate validation, conversion, and result formatting.
-   Use the conversion functions from another Python script.
-   Run directly from the command line.
-   No third-party dependencies.

## Supported SI Prefixes

  Prefix                  Symbol        Power of 10
  ----------------------- ----------- -------------
  Pico                    `p`               10\^-12
  Nano                    `n`                10\^-9
  Micro                   `µ`                10\^-6
  Milli                   `m`                10\^-3
  Centi                   `c`                10\^-2
  Deci                    `d`                10\^-1
  Base unit (no prefix)   *(empty)*           10\^0
  Deca                    `da`                10\^1
  Hecto                   `h`                 10\^2
  Kilo                    `k`                 10\^3
  Mega                    `M`                 10\^6
  Giga                    `G`                 10\^9
  Tera                    `T`                10\^12

**Note:** Prefix symbols are case-sensitive. For example, `m` represents
milli, while `M` represents mega.

## Requirements

-   Python 3.9 or later
-   No external Python packages

## Getting Started

Clone the repository:

``` bash
git clone https://github.com/parsamortazavi/prefixly.git
```

Navigate to the project directory:

``` bash
cd prefixly
```

Run the program:

``` bash
python prefixly.py
```

The program prompts you to enter a number, its source prefix, and its
target prefix.

## Usage

Prefixly can also be imported into another Python script:

``` python
from prefixly import convert, format_result

result = convert("1", "k", "")
print(result)

formatted_result = format_result("1", "M", "k")
print(formatted_result)
```

Output:

``` text
1000
1000
```

-   `convert()` returns the converted value as a `Decimal`.
-   `format_result()` returns the converted value as a formatted string.

## Error Handling

The current implementation validates the numeric input and both prefix
symbols.

It may raise:

-   `decimal.InvalidOperation` if the input cannot be converted to a
    valid `Decimal`.
-   `TypeError` if an input has an unsupported type.
-   `ValueError` if the number is non-finite or a prefix is not
    supported.

## Project Structure

``` text
prefixly/
├── prefixly.py
├── README.md
└── .gitignore
```

## Current Status

**Version:** 1.0.0

This is the initial version of Prefixly. It provides the core SI prefix
conversion functionality, input validation, result formatting, and a
basic command-line interface.

## Roadmap

Possible improvements for future versions:

-   Add automated unit tests.
-   Expand input validation and edge-case coverage.
-   Improve the internal project structure.
-   Create a standard installable Python package.
-   Prepare the project for potential publication on PyPI.
