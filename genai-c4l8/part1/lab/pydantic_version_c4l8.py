"""The same schema in pydantic. This file is NOT run in the lab: pydantic is not installed here and the
lesson keeps the lab to the standard library so it runs anywhere. It is here so you can see that the
validator in schema_c4l8.py is doing the job a schema library does, and that moving to one is a
rename, not a rewrite."""
from pydantic import BaseModel, Field, conint, constr


class GetOrder(BaseModel):
    order_id: constr(pattern=r"^\d{4}$")


class SearchPolicy(BaseModel):
    query: constr(min_length=3, max_length=80)
    top_k: conint(ge=1, le=5) = 3


class IssueRefund(BaseModel):
    order_id: constr(pattern=r"^\d{4}$")
    amount: conint(ge=1, le=200)
    approval: constr(pattern=r"^APR-\d+$")


MODELS = {"get_order": GetOrder, "search_policy": SearchPolicy, "issue_refund": IssueRefund}


def validate(name, args):
    model = MODELS.get(name)
    if model is None:
        return False, ["unknown tool"]
    try:
        model(**args)
    except Exception as exc:
        return False, [str(exc)]
    return True, []
