from pydantic import BaseModel

class Summary(BaseModel):
    title:str
    summary:str
    tags:list[str]

data={"title":"AI","summary":"Ai is a software tool","tags":["ai","tech"]}
s=Summary(**data)
print(s.title)
print(s.tags)