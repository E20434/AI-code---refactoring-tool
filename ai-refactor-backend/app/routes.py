from fastapi import APIRouter
from pydantic import BaseModel
from .parser import parse_code
from .smell_detector import detect_smells
from .refactor_engine import refactor_code
from .metrics import calculate_metrics
from .quality import calculate_quality
from .ai_engine import analyze_with_ai

router = APIRouter()

class CodeInput(BaseModel):
    code: str


@router.post("/analyze")
def analyze_code(data: CodeInput):

    try:
        tree = parse_code(data.code)
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }

    smells = detect_smells(tree, data.code)
    metrics = calculate_metrics(data.code, tree)
    quality = calculate_quality(smells, metrics)
    refactored = refactor_code(data.code)

    # 🔥 AI PART
    ai_analysis = analyze_with_ai(data.code, smells, metrics)

    return {
        "smells": smells,
        "metrics": metrics,
        "quality": quality,
        "refactored_code": refactored,
        "ai_analysis": ai_analysis
    }