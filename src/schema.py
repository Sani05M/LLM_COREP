from pydantic import BaseModel, Field
from typing import List, Optional, Literal, Union

class RuleSource(BaseModel):
    document: str = Field(..., description="Name of the regulatory document")
    reference: str = Field(..., description="Specific article, paragraph or section reference")
    excerpt: str = Field(..., description="Relevant text excerpt from the document")

class COREPOutput(BaseModel):
    template: str = Field(..., description="COREP Template ID (e.g., C 01.00)")
    row: str = Field(..., description="Row ID or reference")
    column: str = Field(..., description="Column ID or reference")
    description: str = Field(..., description="Description of the data point or rule")
    value: Optional[Union[str, float, int]] = Field(None, description="The calculated value or recommendation")
    rule_sources: List[RuleSource] = Field(..., description="List of regulatory sources used")
    confidence: Literal["High", "Medium", "Low"] = Field(..., description="Confidence level in the response")
