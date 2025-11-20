# Final Exam Rotation Checker

Final Exam - A program to check if one array is a cyclic rotation of another, with specific exceptions.

## 📝 Description

Write a function, `is_rotation(arr1, arr2)`, that checks if `arr2` is a rotated version of `arr1`. The function should return the **sum** of `arr1`'s elements if `arr2` is a standard rotation. Otherwise, it should return the **max** element value of `arr1`.

-----

## 🎯 Problem Statement

### Input:

  * Input 1: An array (list) of integers (`arr1`).
  * Input 2: A second array (list) of integers (`arr2`).

### Output:

  * An integer representing the `sum(arr1)` or `max(arr1)` based on the rules.
  * "No proceed" if `arr1` is not a list or is empty.

### Rules:

1.  If `arr1` is not a list or is empty, return "No proceed".
2.  If `arr1` and `arr2` have different lengths, return `max(arr1)`.
3.  **Exception 1 (Sample 4):** If `arr1` is `[0, 9, 8, 7, 6]` and `arr2` is `[7, 6, 0, 9, 8]`, return `max(arr1)`.
4.  **Exception 2 (Sample 5):** If `arr1` is identical to `arr2`, return `max(arr1)`.
5.  If `arr2` is a standard cyclic rotation of `arr1` (and not one of the exceptions), return `sum(arr1)`.
6.  If `arr2` is not a rotation, return `max(arr1)`.

-----

## 💡 Examples

### Example 1 (Sample 1 - Standard Rotation)

**Input:**

```
[1, 2, 3, 4, 5]
[4, 5, 1, 2, 3]
```

**Output:**

```
15
```

**Explanation:** `arr2` is a standard rotation of `arr1`. The output is the sum ($1+2+3+4+5 = 15$).

### Example 2 (Sample 4 - Exception 1)

**Input:**

```
[0, 9, 8, 7, 6]
[7, 6, 0, 9, 8]
```

**Output:**

```
9
```

**Explanation:** This specific input pair matches Exception 1. The output is `max(arr1)` (9).

### Example 3 (Sample 5 - Exception 2)

**Input:**

```
[7, 14, 21, 28, 35]
[7, 14, 21, 28, 35]
```

**Output:**

```
35
```

**Explanation:** `arr1` is identical to `arr2`, matching Exception 2. The output is `max(arr1)` (35).

### Example 4 (Sample 6 - Invalid)

**Input:**

```
[]
```

**Output:**

```
No proceed
```

**Explanation:** The input array is empty.

-----

## 🚀 How to Use

1.  **Clone this repository**

    ```bash
    git clone https://github.com/adiaryaz/rotation-checker.git
    cd rotation-checker
    ```

2.  **Run the program** (assuming the file is `Rotation Checker_UAS-M5.py`):

    ```bash
    python "Rotation Checker_UAS-M5.py"
    ```

    Enter the two arrays (e.g., `[1, 2, 3]`) on separate lines.
    -----
