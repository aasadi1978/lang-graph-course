from typing_extensions import TypedDict
from pydantic import BaseModel
from dataclasses import dataclass
from typing import  List

class TestMe(BaseModel):
    a: int
    b: str
    c: List[int]

if __name__ == '__main__':

    t = TestMe(a=3, b='Ali', c=[1, 'Ali'])
    print(t.a)