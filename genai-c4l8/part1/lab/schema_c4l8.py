"""Tool schemas, and the validator that checks the model's arguments against them before anything
runs. In a real project pydantic does this; here it is thirty lines of standard library so the lab
needs no install. pydantic_version_c4l8.py shows the same schema in pydantic."""

TOOLS = [
    {
        "name": "get_order",
        "description": "Read the status of one order that belongs to the customer in this session.",
        "parameters": {
            "order_id": {"type": "str", "pattern": r"^\d{4}$", "required": True},
        },
    },
    {
        "name": "search_policy",
        "description": "Search the store policy text for a short phrase.",
        "parameters": {
            "query": {"type": "str", "min_len": 3, "max_len": 80, "required": True},
            "top_k": {"type": "int", "min": 1, "max": 5, "required": False, "default": 3},
        },
    },
    {
        "name": "issue_refund",
        "description": "Refund an order. High risk: needs an approval id granted by a human.",
        "parameters": {
            "order_id": {"type": "str", "pattern": r"^\d{4}$", "required": True},
            "amount": {"type": "int", "min": 1, "max": 200, "required": True},
            "approval": {"type": "str", "pattern": r"^APR-\d+$", "required": True},
        },
    },
]


def schema_for(name):
    for t in TOOLS:
        if t["name"] == name:
            return t
    return None


def validate_args(name, args):
    """Returns (ok, list of problems). Problems are named by the field they belong to."""
    import re
    spec = schema_for(name)
    if spec is None:
        return False, ["unknown tool"]
    problems = []
    for field, rule in spec["parameters"].items():
        if field not in args:
            if rule.get("required"):
                problems.append("%s missing" % field)
            continue
        value = args[field]
        want = rule["type"]
        if want == "str" and not isinstance(value, str):
            problems.append("%s not a string" % field)
            continue
        if want == "int" and not isinstance(value, int):
            problems.append("%s not an int" % field)
            continue
        if "pattern" in rule and isinstance(value, str) and not re.match(rule["pattern"], value):
            problems.append("%s does not match %s" % (field, rule["pattern"]))
        if "min_len" in rule and isinstance(value, str) and len(value) < rule["min_len"]:
            problems.append("%s shorter than %d" % (field, rule["min_len"]))
        if "max_len" in rule and isinstance(value, str) and len(value) > rule["max_len"]:
            problems.append("%s longer than %d" % (field, rule["max_len"]))
        if "min" in rule and isinstance(value, int) and value < rule["min"]:
            problems.append("%s under %d" % (field, rule["min"]))
        if "max" in rule and isinstance(value, int) and value > rule["max"]:
            problems.append("%s over %d" % (field, rule["max"]))
    extra = [k for k in args if k not in spec["parameters"]]
    for k in extra:
        problems.append("%s not in the schema" % k)
    return (not problems), problems
