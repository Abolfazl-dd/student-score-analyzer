# Student Score Analyzer

## 1. Description

Student Score Analyzer is a Python project that analyzes student scores and returns a summary of their results.

It calculates basic statistics and determines how many students passed based on a configurable passing mark.

The main function is `analyze_scores()`.

## 2. Features

The function returns a dictionary containing:

- **Count:** Total number of scores.
- **Average:** Arithmetic mean of all scores.
- **Highest:** Highest score in the dataset.
- **Lowest:** Lowest score in the dataset.
- **Passed:** Number of scores equal to or greater than the passing mark.

The default passing mark is `50`, but it can be customized.

## 3. Input Validation

The function validates its inputs to prevent invalid data from affecting the results.

It rejects:

- Non-list inputs.
- Empty score lists.
- Non-numeric values such as strings.
- Boolean values (`True` and `False`).
- Scores outside the range of `0` to `100`.
- `NaN` (Not a Number).
- Positive and negative infinity.
- Invalid passing marks, including non-numeric values, Boolean values, `NaN`, infinity, and values outside the range of `0` to `100`.

Invalid inputs raise a `ValueError`.

## 4. Example

```python
from day18 import analyze_scores

scores = [40, 60, 80, 90]

result = analyze_scores(scores)

print(result)
```

Expected output:

```python
{
    "count": 4,
    "average": 67.5,
    "highest": 90,
    "lowest": 40,
    "passed": 3
}
```

You can also customize the passing mark:

```python
result = analyze_scores(scores, pass_mark=60)
```

## 5. Requirements

- Python 3
- pytest

Install pytest if it is not already installed:

```bash
python -m pip install pytest
```

## 6. Project Structure

```text
day18-student-score-analyzer/
│
├── day18.py
└── README.md
```

## 7. Running Tests

Run the following command from the project directory:

```bash
python -m pytest day18.py -v
```

The test suite checks valid inputs, invalid inputs, boundary conditions, and the correctness of the returned results.

## 8. Testing Results

The current test suite contains 13 tests, all of which passed.

```text
13 passed
```

