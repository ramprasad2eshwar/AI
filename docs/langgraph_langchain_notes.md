# LangGraph + LangChain Familiarization Notes

## LangChain
- **Purpose**: Standardized building blocks for prompts, models, output parsers, tools, and memory.
- **Key concepts**:
  - `ChatPromptTemplate` for structured prompts.
  - `OutputParser` for structured outputs (e.g., Pydantic schema).
  - `Runnable` pipelines for chaining prompt -> model -> parser.

## LangGraph
- **Purpose**: Orchestrates multiple steps (nodes) as a stateful graph.
- **Key concepts**:
  - **State** is a dictionary passed between nodes.
  - **Nodes** are Python callables that accept/return state.
  - **Edges** define workflow transitions.

## Suggested Learning Path
1. Build a single-node chain (prompt -> LLM -> parser).
2. Wrap it as a LangGraph node that updates shared state.
3. Add parsing node before classification node in the graph.

## Next-Step Example Structure
- `parser_node`: extracts contract text from document.
- `classification_node`: uses LLM to return contract type + industry.
