def is_eligible(age: int, has_license: bool) -> bool:
    if age >= 18:
        if has_license:
            return True
    return False


def label_for_score(score: int) -> str:
    if score > 50:
        result = "pass"
    else:
        result = "fail"
    return result
