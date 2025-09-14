from typing import Dict, Any


def del_keys_with_none_value(input: Dict[Any, Any]) -> Dict[Any, Any]:
    output = {key: value for key, value in input.items() if value is not None}
    return output
