import ast


def calculate_metrics(code: str, tree):

    metrics = {}

    # ----------------------
    # 1 Lines of Code (LOC)
    # ----------------------
    lines = code.split("\n")
    metrics["loc"] = len([line for line in lines if line.strip() != ""])

    # ----------------------
    # 2 Number of Functions
    # ----------------------
    functions = [node for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)]
    metrics["functions"] = len(functions)

    # ----------------------
    # 3 Number of Classes
    # ----------------------
    classes = [node for node in ast.walk(tree) if isinstance(node, ast.ClassDef)]
    metrics["classes"] = len(classes)

    # ----------------------
    # 4 Cyclomatic Complexity
    # ----------------------
    metrics["complexity"] = calculate_complexity(tree)

    return metrics


def calculate_complexity(tree):

    complexity = 1  # base value

    for node in ast.walk(tree):

        if isinstance(node, (
            ast.If,
            ast.For,
            ast.While,
            ast.And,
            ast.Or,
            ast.ExceptHandler
        )):
            complexity += 1

    return complexity