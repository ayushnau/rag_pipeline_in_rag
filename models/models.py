from pydantic import BaseModel, Field
from typing import List

class Chunk(BaseModel):
	id: str
	text: str
	source: str
	embeddings: List[float]


class Query(BaseModel):
	text:str= Field(
		max_length= 500,
		min_length= 10
		)


# chunk = Chunk(
#     text="23",
#     id="asdf",
#     source="adsf",
#     embeddings=[323.23]
# )
# print(chunk)
# print(chunk.model_dump())