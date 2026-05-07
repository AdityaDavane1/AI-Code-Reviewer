from typing import TypedDict

class CodeReviewState(TypedDict):
    code: str
    bugs: str
    fix: str
    review: str
    iterations: int