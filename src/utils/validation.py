from typing import Any

def is_nonempty_str(x: Any) -> bool:
    return isinstance(x, str) and len(x.strip()) > 0
