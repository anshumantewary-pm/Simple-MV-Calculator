# Simple MV Calculator

A small Python program that multiplies money supply (M) by the velocity of money (V), the left-hand side of the Quantity Theory of Money equation MV = PT.

## What it does

- **Inputs:** Money Supply `M` and Velocity of Money `V`, typed at the prompt.
- **Logic:** both values are converted to `float` and multiplied: `MV = M * V`.
- **Output:** prints `Result: MV = <value>`.
- If either value is not a number, it prints `Please enter valid numeric values.` instead of crashing.

The program calculates only MV. It does not ask for or use the price level (P) or transactions (T).

I built it while studying money supply in class, to connect the economics formula to a few lines of code.

## Concepts practised

- Defining and calling a function (`def mv_calculator()`)
- Reading user input with `input()`
- Type conversion with `float()`
- Error handling with `try` / `except ValueError`
- f-strings for formatted output

## How to run

Requires Python 3. The filename starts with `#` and contains spaces, so quote it:

```bash
python3 "# Simple MV Calculator in Python.py"
```

## Example session

```text
---- MV Calculator ----
Enter Money Supply (M): 1000
Enter Velocity of Money (V): 4

Result: MV = 4000.0
```

With invalid input:

```text
---- MV Calculator ----
Enter Money Supply (M): abc
Please enter valid numeric values.
```

## Files

| File | Description |
| --- | --- |
| `# Simple MV Calculator in Python.py` | The calculator script |
| `README.md` | This file |

A beginner Python exercise linking basic programming to an economics topic.

## Author

Anshuman Tewary · [GitHub](https://github.com/anshumantewary-pm) · [LinkedIn](https://www.linkedin.com/in/tewary-anshuman/)
