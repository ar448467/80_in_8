from enum import Enum

class AnswerType(Enum):
    INTEGER = "integer"
    DECIMAL = "decimal"
    FRACTION = "fraction"

def clean_val(val) -> str:
    try:
        val = float(val)
    except:
        return str(val)

    val = round(val, 8)

    if val.is_integer():
        return str(int(val))

    return str(round(val, 3)).rstrip('0').rstrip('.')
