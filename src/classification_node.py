"""LangGraph node for contract classification."""

from __future__ import annotations

from typing import Any, Dict

from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field


class ContractClassification(BaseModel):
    contract_type: str = Field(..., description="The most likely contract type.")
    industry: str = Field(..., description="The most likely industry for the contract.")


def build_classification_chain(llm: Any):
    parser = PydanticOutputParser(pydantic_object=ContractClassification)

    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "You are a legal document classifier. Return JSON that matches the schema.",
            ),
            (
                "human",
                "Classify this contract.\n\n{contract_text}\n\n{format_instructions}",
            ),
        ]
    )

    return prompt.partial(format_instructions=parser.get_format_instructions()) | llm | parser


def classification_node(state: Dict[str, Any], chain: Any) -> Dict[str, Any]:
    contract_text = state.get("contract_text", "")
    result = chain.invoke({"contract_text": contract_text})
    return {
        **state,
        "contract_type": result.contract_type,
        "industry": result.industry,
    }
