"""Coding style tests (PEP 8, type annotations, and docstrings).

DO NOT MODIFY THIS FILE
"""

import ast
import inspect
from pathlib import Path
import re
import tokenize

from answering_machine import answer_call as screener

TARGET_FILE = Path(screener.__file__)
SNAKE_CASE_RE = re.compile(r"^_?[a-z][a-z0-9_]*$|^__[a-z0-9_]+__$")


def _read_source() -> str:
    return TARGET_FILE.read_text(encoding="utf-8")


def _parse_ast() -> ast.Module:
    return ast.parse(_read_source(), filename=str(TARGET_FILE))


# =====================================================================
# PROFICIENT STYLE TESTS (PEP 8)
# =====================================================================


def test_style_proficient_line_length():
    """All lines should be 79 characters or fewer (PEP 8)."""
    violations = []
    for lineno, line in enumerate(_read_source().splitlines(), start=1):
        if len(line) > 79:
            violations.append(f"Line {lineno} is {len(line)} chars (max 79)")
    assert not violations, "Line length violations:\n" + "\n".join(violations)


def test_style_proficient_trailing_whitespace_and_eof_newline():
    """No trailing whitespace on lines, and file must end with a newline."""
    source = _read_source()
    assert source.endswith("\n"), "File must end with a single newline (\\n)."
    assert not source.endswith("\n\n"), (
        "File should end with a single newline, not multiple blank lines."
    )

    violations = []
    for lineno, line in enumerate(source.splitlines(), start=1):
        if line != line.rstrip(" \t"):
            violations.append(f"Line {lineno} has trailing whitespace")
    assert not violations, "Trailing whitespace found:\n" + "\n".join(violations)


def test_style_proficient_two_blank_lines_before_top_level_defs():
    """Top-level functions must be preceded by 2 blank lines (PEP 8)."""
    lines = _read_source().splitlines()
    tree = _parse_ast()
    violations = []

    for node in tree.body:
        if isinstance(node, ast.FunctionDef):
            # Walk upward past any decorators
            start_line = (
                node.decorator_list[0].lineno
                if node.decorator_list
                else node.lineno
            )
            # Count blank lines immediately above start_line
            idx = start_line - 2  # 0-based index of line above def
            blank_count = 0
            while idx >= 0 and lines[idx].strip() == "":
                blank_count += 1
                idx -= 1
            # Only enforce if there is code/comments above the function
            if idx >= 0 and blank_count != 2:
                violations.append(
                    f"Function '{node.name}' on line {start_line} has "
                    f"{blank_count} blank line(s) before it (expected 2)"
                )

    assert not violations, "Blank line spacing violations:\n" + "\n".join(violations)


def test_style_proficient_snake_case_naming():
    """All functions, parameters, and local variables must use snake_case."""
    tree = _parse_ast()
    violations = []

    for node in ast.walk(tree):
        # Function names
        if isinstance(node, ast.FunctionDef):
            if not SNAKE_CASE_RE.match(node.name):
                violations.append(
                    f"Line {node.lineno}: function '{node.name}' is not snake_case"
                )
            # Parameter names
            for arg in node.args.args:
                if not SNAKE_CASE_RE.match(arg.arg):
                    violations.append(
                        f"Line {arg.lineno}: parameter '{arg.arg}' is not snake_case"
                    )

        # Variable assignments (e.g., myVar = 5)
        elif isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    # Allow UPPER_CASE constants at module level
                    if target.id.isupper():
                        continue
                    if not SNAKE_CASE_RE.match(target.id):
                        violations.append(
                            f"Line {node.lineno}: variable '{target.id}' is not snake_case"
                        )

    assert not violations, "Naming convention violations:\n" + "\n".join(violations)


def test_style_proficient_comma_and_operator_spacing():
    """Commas should be followed by a space; comparison/assignment operators
    should have spaces around them (excluding default parameter values)."""
    violations = []
    comparison_ops = {"==", "!=", "<=", ">=", "<", ">"}

    with TARGET_FILE.open("rb") as f:
        tokens = list(tokenize.generate_tokens(f.readline))

    for i, tok in enumerate(tokens):
        # Check space after comma (unless followed by newline or closing bracket)
        if tok.type == tokenize.OP and tok.string == ",":
            if i + 1 < len(tokens):
                next_tok = tokens[i + 1]
                if next_tok.type not in (
                    tokenize.NL,
                    tokenize.NEWLINE,
                    tokenize.COMMENT,
                ) and next_tok.string not in (")", "]", "}"):
                    if tok.end[0] == next_tok.start[0] and tok.end[1] == next_tok.start[1]:
                        violations.append(
                            f"Line {tok.start[0]}: missing space after comma"
                        )

        # Check spaces around comparison operators
        if tok.type == tokenize.OP and tok.string in comparison_ops:
            prev_tok = tokens[i - 1]
            next_tok = tokens[i + 1]
            if prev_tok.end[0] == tok.start[0] and prev_tok.end[1] == tok.start[1]:
                violations.append(
                    f"Line {tok.start[0]}: missing space before '{tok.string}'"
                )
            if tok.end[0] == next_tok.start[0] and tok.end[1] == next_tok.start[1]:
                violations.append(
                    f"Line {tok.start[0]}: missing space after '{tok.string}'"
                )

    assert not violations, "Spacing violations:\n" + "\n".join(violations)


# =====================================================================
# EXCEEDS STYLE TESTS (DOCSTRINGS & TYPE ANNOTATIONS)
# =====================================================================


def test_style_exceeds_module_docstring():
    """Module should include a top-level docstring."""
    tree = _parse_ast()
    docstring = ast.get_docstring(tree)
    assert docstring and docstring.strip(), (
        "answer_call.py is missing a module-level docstring at the top of the file."
    )


def test_style_exceeds_function_docstring():
    """answer_call() must include a descriptive docstring."""
    docstring = inspect.getdoc(screener.answer_call)
    assert docstring and len(docstring.strip()) >= 10, (
        "answer_call() is missing a docstring (or it is too brief)."
    )


def test_style_exceeds_parameter_type_annotations():
    """All parameters of answer_call() must have type annotations."""
    sig = inspect.signature(screener.answer_call)
    missing = [
        name
        for name, param in sig.parameters.items()
        if param.annotation is inspect.Parameter.empty
    ]
    assert not missing, (
        f"answer_call() is missing type annotations for parameter(s): {', '.join(missing)}"
    )


def test_style_exceeds_return_type_annotation():
    """answer_call() must have a return type annotation."""
    sig = inspect.signature(screener.answer_call)
    assert sig.return_annotation is not inspect.Signature.empty, (
        "answer_call() is missing a return type annotation (e.g., -> bool | str)."
    )
