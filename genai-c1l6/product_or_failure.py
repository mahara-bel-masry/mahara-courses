#!/usr/bin/env python3
"""C1 L6 deliverable: a function that returns a validated Product or a known failure.

No model is called here. The five inputs are fixed strings written by hand for the demo.
Failure kinds: parse (not JSON), schema (JSON but not the schema), content (schema ok, wrong values).
"""
import json
from dataclasses import dataclass
from typing import Literal

from pydantic import BaseModel, Field, ValidationError


class Product(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    price: float = Field(gt=0)
    currency: Literal["EGP", "USD"]
    in_stock: bool
    tags: list[str] = Field(min_length=1, max_length=5)


@dataclass
class Failure:
    kind: Literal["parse", "schema", "content"]
    reason: str


def product_or_failure(text, expected_price):
    try:
        obj = json.loads(text)
    except json.JSONDecodeError as e:
        return Failure("parse", f"{e.msg} at {e.pos}")
    try:
        product = Product.model_validate(obj)
    except ValidationError as e:
        first = e.errors()[0]
        return Failure("schema", f"{'.'.join(str(x) for x in first['loc'])} {first['type']}")
    if product.price != expected_price:
        return Failure("content", f"price {product.price} != {expected_price}")
    return product


CASES = {
    "good": '{"name": "شاحن سريع 65 واط", "price": 850, "currency": "EGP", "in_stock": true, "tags": ["شحن"]}',
    "prose": "Here is a JSON string with the values",
    "no_tags": '{"name": "شاحن", "price": 850, "currency": "EGP", "in_stock": true}',
    "empty_name": '{"name": "", "price": 850, "currency": "EGP", "in_stock": true, "tags": ["شحن"]}',
    "copied_example": '{"name": "كابل USB-C", "price": 120, "currency": "EGP", "in_stock": true, "tags": ["كابل"]}',
}

if __name__ == "__main__":
    print("== C1 L6 product_or_failure demo: 5 fixed inputs, expected price 850")
    for name, text in CASES.items():
        r = product_or_failure(text, 850)
        if isinstance(r, Failure):
            print(f"{name:<15} FAIL kind={r.kind} reason={r.reason}")
        else:
            print(f"{name:<15} OK   name={r.name!r} price={r.price}")
    print("PASS: demo finished")
