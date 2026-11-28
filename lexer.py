from collections import Counter
import re

KEYWORDS = {"if", "else", "while", "int", "float"}

TOKEN_SPECIFICATION = [
    ("COMMENT", r"//[^\n]*"),
    ("NUMBER", r"\d+(\.\d+)?"),
    ("IDENTIFIER", r"[A-Za-z_][A-Za-z0-9_]*"),
    ("OPERATOR", r"==|!=|<=|>=|[+\-*/<>]"),
    ("ASSIGNMENT", r"="),
    ("SEPARATOR", r"[;,(){}]"),
    ("WHITESPACE", r"[ \t\r\n]+"),
    ("INVALID", r"."),
]

COMBINED_REGEX = re.compile(
    "|".join(f"(?P<{name}>{regex})" for name, regex in TOKEN_SPECIFICATION)
)


def compute_line_starts(source_code: str) -> list[int]:
    """Return 0-based character indices where each 1-based line begins."""
    starts = [0]
    for idx, ch in enumerate(source_code):
        if ch == "\n":
            starts.append(idx + 1)
    return starts


def get_line_and_column(pos: int, line_starts: list[int]) -> tuple[int, int]:
    """Convert a 0-based string index into 1-based (line, column)."""
    line_num = 1
    for i, start_idx in enumerate(line_starts):
        if start_idx <= pos:
            line_num = i + 1
        else:
            break
    col_num = pos - line_starts[line_num - 1] + 1
    return line_num, col_num


def analyze_lexical(source_code: str) -> dict:
    line_starts = compute_line_starts(source_code)
    tokens = []
    errors = []
    stats = Counter()

    for match in COMBINED_REGEX.finditer(source_code):
        token_type = match.lastgroup
        lexeme = match.group()
        line, column = get_line_and_column(match.start(), line_starts)

        if token_type in ("WHITESPACE", "COMMENT"):
            continue

        if token_type == "INVALID":
            errors.append(
                {
                    "lexeme": lexeme,
                    "line": line,
                    "column": column,
                    "message": (
                        f"Lexical error at line {line}, column {column}: "
                        f"unexpected character '{lexeme}'"
                    ),
                }
            )
            continue

        if token_type == "IDENTIFIER" and lexeme in KEYWORDS:
            token_type = "KEYWORD"

        tokens.append({"type": token_type, "lexeme": lexeme, "line": line})
        stats[token_type] += 1

    return {
        "tokens": tokens,
        "errors": errors,
        "stats": dict(stats),
        "total_tokens": len(tokens),
    }


def print_report(title: str, source_code: str) -> None:
    print(f"=== {title} ===")
    result = analyze_lexical(source_code)
    for tok in result["tokens"]:
        print(f"  Line {tok['line']}: ({tok['type']}, {tok['lexeme']!r})")
    for err in result["errors"]:
        print(f"  ERROR -> {err['message']}")
    print(f"  Total tokens: {result['total_tokens']}")
    print(f"  Statistics: {result['stats']}\n")


if __name__ == "__main__":
    tests = [
        ("Test 1", "int x = 12;"),
        ("Test 2", "float result = 3.14 + value;"),
        ("Test 3", "if (x >= 10) {\nx = x - 1; }"),
        ("Test 4", "int 2x = 10;"),
        ("Test 5", "int x = 10 @ 2;;"),
        (
            "Exercise 4 Example",
            "int x = 10; // initialize x\nfloat y = 2.5;",
        ),
    ]
    for name, code in tests:
        print_report(name, code)
