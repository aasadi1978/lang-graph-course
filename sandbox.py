from typing_extensions import TypedDict
from pydantic import BaseModel
from dataclasses import dataclass
from typing import  List
import requests
from pprint import pprint

ticker = 'aapl'
api_key = 'Zoth4lfePvv5zwm6niyUWELrgUdJcFB4'
url = f'https://financialmodelingprep.com/stable/search-symbol?query={ticker}&apikey={api_key}'

dcf_url = f"https://financialmodelingprep.com/stable/discounted-cash-flow?symbol={ticker}&apikey={api_key}"

dcf_url = f"https://financialmodelingprep.com/stable/custom-discounted-cash-flow?symbol={ticker}&apikey={api_key}"

try:
    d = pprint(requests.get(dcf_url).json())
except Exception:
    print('No data found')
    exit(1)

print(d)

# class TestMe(BaseModel):
#     a: int
#     b: str
#     c: List[int]

# if __name__ == '__main__':

#     t = TestMe(a=3, b='Ali', c=[1, 'Ali'])
#     print(t.a)