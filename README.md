# Practical Assignment 1 (PW1): Lexical Analysis

## Exercise 1: Identify Tokens

### Source Code
```c
int x = 25; float y = x + 3.5; if (y > 20) {
y = y - 1;
}
```

### Lexemes and Token Types
| Lexeme | Token Type |
| :--- | :--- |
| `int` | `KEYWORD` |
| `x` | `IDENTIFIER` |
| `=` | `ASSIGNMENT_OPERATOR` |
| `25` | `INTEGER` |
| `;` | `SEPARATOR` |
| `float` | `KEYWORD` |
| `y` | `IDENTIFIER` |
| `=` | `ASSIGNMENT_OPERATOR` |
| `x` | `IDENTIFIER` |
| `+` | `ARITHMETIC_OPERATOR` |
| `3.5` | `FLOAT` |
| `;` | `SEPARATOR` |
| `if` | `KEYWORD` |
| `(` | `SEPARATOR` |
| `y` | `IDENTIFIER` |
| `>` | `RELATIONAL_OPERATOR` |
| `20` | `INTEGER` |
| `)` | `SEPARATOR` |
| `{` | `SEPARATOR` |
| `y` | `IDENTIFIER` |
| `=` | `ASSIGNMENT_OPERATOR` |
| `y` | `IDENTIFIER` |
| `-` | `ARITHMETIC_OPERATOR` |
| `1` | `INTEGER` |
| `;` | `SEPARATOR` |
| `}` | `SEPARATOR` |

### Questions
* **Keywords:** `int`, `float`, `if`
* **Identifiers:** `x` (3 occurrences), `y` (4 occurrences)
* **Constants:** 3 integer constants (`25`, `20`, `1`) and 1 floating-point constant (`3.5`)
* **Difference between `=` and `==`:** `=` is the assignment operator (stores a value in a variable), whereas `==` is the relational equality operator (compares two values and returns a boolean).
* **Role of whitespace:** Separates adjacent lexemes (e.g., `int` and `x`) and is ignored once token boundaries are determined (while optionally tracking line/column numbers).

---

## Exercise 2: Define Token Patterns

| Token | Example | Regular Expression |
| :--- | :--- | :--- |
| Identifier | `total`, `x1` | `[A-Za-z_][A-Za-z0-9_]*` |
| Integer | `25`, `100` | `[0-9]+` |
| Real number | `3.14`, `0.5` | `[0-9]+\.[0-9]+` |
| Addition operator | `+` | `\+` |
| Relational operators | `<`, `>=`, `==` | `<=|>=|==|!=|<|>` |
| Assignment operator | `=` | `=` |
| Separator | `;`, `,`, `(`, `)` | `[;,()]` |

* **Why recognize `>=` as one token instead of `>` and `=`?** Because `>=` is a single compound relational operator. Splitting it into `>` followed by `=` would break syntax parsing (turning a comparison into a comparison followed by an assignment).

---

## Exercises 3 & 4: Python Lexical Analyzer

### Running the Code
```bash
python lexer.py
```

### Features Implemented (`lexer.py`)
* Recognizes `KEYWORD`, `IDENTIFIER`, `NUMBER` (integers and floats), `OPERATOR`, `ASSIGNMENT`, and `SEPARATOR`.
* Ignores whitespace and single-line comments (`// ...`).
* Tracks **line numbers** for every token and reports exact **line and column numbers** for invalid characters.
* Computes token count statistics per category.

### Part B: Implementation Questions
1. **Purpose of `TOKEN_SPECIFICATION`:** Maps each token type name to its regular expression pattern in priority order so they can be compiled into a single named-group regex.
2. **Identifier vs. Number pattern:** Identifiers must begin with a letter or underscore (`[A-Za-z_][A-Za-z0-9_]*`) so they cannot start with digits, while numbers start with digits (`\d+(\.\d+)?`).
3. **Role of `re.finditer()`:** Scans the input string left-to-right and yields non-overlapping `Match` objects with each matched lexeme, position, and group name (`match.lastgroup`).
4. **Why keywords are checked after identifiers:** Keywords match the general identifier pattern. Checking `lexeme in KEYWORDS` after matching `IDENTIFIER` prevents prefix collisions (such as `integer` being split into `int` + `eger`).
5. **Purpose of `INVALID`:** Acts as a catch-all (`r"."`) at the end of the specification to flag unrecognized characters without stopping the scan.

### Part C & Exercise 4 Test Results Summary
* **Test 1 (`int x = 12;`):** 5 tokens (`KEYWORD`, `IDENTIFIER`, `ASSIGNMENT`, `NUMBER`, `SEPARATOR`), 0 errors.
* **Test 2 (`float result = 3.14 + value;`):** 7 tokens (`KEYWORD`, `IDENTIFIER`, `ASSIGNMENT`, `NUMBER`, `OPERATOR`, `IDENTIFIER`, `SEPARATOR`), 0 errors.
* **Test 3 (`if (x >= 10) {\nx = x - 1; }`):** 14 tokens across lines 1 and 2, 0 errors.
* **Test 4 (`int 2x = 10;`):** Tokenizes `2` as `NUMBER` followed by `x` as `IDENTIFIER` (since numeric literals match digits first; rejected later during syntax analysis).
* **Test 5 (`int x = 10 @ 2;;`):** Reports `Lexical error at line 1, column 12: unexpected character '@'` and continues scanning the remaining tokens.
* **Exercise 4 Example (`int x = 10; // initialize x\nfloat y = 2.5;`):** Ignores `// initialize x`, outputs 10 tokens across lines 1–2 (`KEYWORD`: 2, `IDENTIFIER`: 2, `ASSIGNMENT`: 2, `NUMBER`: 2, `SEPARATOR`: 2).

---

## Exercise 5: Maximal Munch

1. **Why must `>=` be recognized as one token?** It represents the single greater-than-or-equal-to operator; splitting it breaks the grammar expected by the parser.
2. **Why distinguish `==` from two `=` operators?** `==` performs equality comparison, while `=` performs variable assignment.
3. **What happens if `>` is matched before `>=`?** In `b >= 10`, the lexer would emit `(OPERATOR, '>')` followed by `(ASSIGNMENT, '=')`, causing a syntax error.
4. **Another longest-match example:** `<=` vs `<`, `!=` vs `!`, or `&&` vs `&`.
