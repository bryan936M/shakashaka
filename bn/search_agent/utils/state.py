from typing import Any, TypedDict

from pydantic import BaseModel, Field


class Location(BaseModel):
    """User's location

    Args:
        BaseModel (_type_): A base class for creating Pydantic models.
    """
    country: str
    city: str


class ClientMetadata(BaseModel):
    """Information about the user using the search agent

    Args:
        BaseModel (_type_): A base class for creating Pydantic models.
    """
    first_name: str
    last_name: str
    location: Location | None

class QueryConcepts(BaseModel):
    """Information extracted from the user's query

    Args:
        BaseModel (_type_): A base class for creating Pydantic models.
    """
    keywords: list[str] = Field(...,max_length=3, description="3 keyword searches for live, messy web articles.")
    entities: list[str] = Field(..., max_length=2, description="1–2 specific nouns (people, places, things)")

class MessageState(TypedDict):
    """The shared memory accessible to all nodes

    Args:
        TypedDict (_type_): A simple typed namespace.
    """
    query: str
    client: ClientMetadata
    concepts: QueryConcepts
    results: list[Any] | None
    response: str | None