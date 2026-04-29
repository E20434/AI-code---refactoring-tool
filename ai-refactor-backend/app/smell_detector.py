import ast

def detect_smells(tree,code):

    smells = []

    for node in ast.walk(tree):

        # ------------------------
        # 1 Long Function
        # ------------------------
        if isinstance(node, ast.FunctionDef):

            if len(node.body) > 15:
                smells.append({
                    "type": "Long Function",
                    "function": node.name,
                    "line": node.lineno
                })

        # ------------------------
        # 2 Too Many Parameters
        # ------------------------
        if isinstance(node, ast.FunctionDef):

            if len(node.args.args) > 5:
                smells.append({
                    "type": "Too Many Parameters",
                    "function": node.name,
                    "line": node.lineno
                })

        # ------------------------
        # 3 Deep Nesting
        # ------------------------
        if isinstance(node, (ast.If, ast.For, ast.While)):

            depth = get_depth(node)

            if depth > 3:
                smells.append({
                    "type": "Deep Nesting",
                    "line": node.lineno
                })

        # ------------------------
        # 4 Large Class
        # ------------------------
        if isinstance(node, ast.ClassDef):

            method_count = 0

            for item in node.body:
                if isinstance(item, ast.FunctionDef):
                    method_count += 1

            if method_count > 10:
                smells.append({
                    "type": "Large Class",
                    "class": node.name,
                    "line": node.lineno
                })

    # ------------------------
    # 5 Poor Variable Names
    # ------------------------

    seen_variables = set()

    for node in ast.walk(tree):
        if isinstance(node, ast.Name):
            if len(node.id) <= 1 and node.id not in seen_variables:
                seen_variables.add(node.id)

                smells.append({
                    "type": "Poor Variable Name",
                    "variable": node.id,
                    "line": node.lineno
                })
    # ------------------------
    # 6 Duplicate Code (simple)
    # ------------------------

    duplicate_lines = detect_duplicate_lines(code)

    for line in duplicate_lines:
        smells.append({
            "type": "Duplicate Code",
            "code": line
        })

    return smells


def get_depth(node, depth=0):

    max_depth = depth

    for child in ast.iter_child_nodes(node):

        if isinstance(child, (ast.If, ast.For, ast.While)):
            max_depth = max(max_depth, get_depth(child, depth + 1))

    return max_depth


def detect_duplicate_lines(code: str):

    lines = [line.strip() for line in code.split("\n") if line.strip() != ""]

    seen = set()
    duplicates = set()

    for line in lines:
        if line in seen:
            duplicates.add(line)
        else:
            seen.add(line)

    return list(duplicates)