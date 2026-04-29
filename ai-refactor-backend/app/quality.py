def calculate_quality(smells, metrics):

    score = 100

    # ----------------------
    # 1 Smell Penalty
    # ----------------------
    smell_penalty = len(smells) * 5
    score -= smell_penalty

    # ----------------------
    # 2 Complexity Penalty
    # ----------------------
    complexity_penalty = metrics["complexity"] * 2
    score -= complexity_penalty

    # ----------------------
    # 3 Large Code Penalty
    # ----------------------
    loc_penalty = 0
    if metrics["loc"] > 50:
        loc_penalty = 5
        score -= loc_penalty

    # ----------------------
    # 4 Too Many Functions
    # ----------------------
    func_penalty = 0
    if metrics["functions"] > 10:
        func_penalty = 5
        score -= func_penalty

    # ----------------------
    # Final Adjustments
    # ----------------------
    score = max(score, 0)

    grade = get_grade(score)

    return {
        "score": score,
        "grade": grade,
        "breakdown": {
            "smell_penalty": smell_penalty,
            "complexity_penalty": complexity_penalty,
            "loc_penalty": loc_penalty,
            "function_penalty": func_penalty
        }
    }


def get_grade(score):

    if score >= 90:
        return "A"
    elif score >= 75:
        return "B"
    elif score >= 60:
        return "C"
    elif score >= 40:
        return "D"
    else:
        return "F"