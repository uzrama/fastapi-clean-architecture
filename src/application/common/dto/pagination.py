from pydantic import BaseModel, Field


class PaginationQuery(BaseModel):
    """Query parameters for pagination."""

    limit: int = Field(100, ge=1, le=100)
    offset: int = Field(0, ge=0)
