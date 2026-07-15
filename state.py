#  lets create a graph
#  first thing we create is a state



import os

# 1 typed Dict
from typing import TypedDict

class State(TypedDict):
    topic: str
    summary: str
    score: int

#  2 pydantic approach

from pydantic import BaseModel, field_validator

class State(BaseModel):
    topic: str
    score: int
    summary: str = ""

    @field_validator('score')
    def score_positive(cls, v):
        if v < 0:
            raise ValueError("Score must be positive")
        return v

#  3  python dataclasses

# from dataclasses import dataclass, field

# @dataclass
# class State:
#     topic: str = ""
#     summary: str = ""
#     messages: list = field(default_factory=list)

# 4 langgraph

# from langgraph.graph import MessagesState

# class State(MessagesState):
#     topic: str = ""
#     summary: str = ""
