import asyncio
import logging

from pydantic import Field

from nat.builder.builder import Builder
from nat.builder.framework_enum import LLMFrameworkEnum
from nat.builder.function_info import FunctionInfo
from nat.cli.register_workflow import register_function
from nat.data_models.function import FunctionBaseConfig

from nat.data_models.component_ref import LLMRef, FunctionRef

logger = logging.getLogger(__name__)

class WebSearchToolConfig(FunctionBaseConfig, name="web_search_tool"):
    pass

@register_function(config_type=WebSearchToolConfig, framework_wrappers=[LLMFrameworkEnum.LANGCHAIN])
async def web_search_tool_function(_config: WebSearchToolConfig, _builder: Builder):
    from ddgs import DDGS

    async def _search(query: str) -> str:
        """
        Searches the web for the given query.

        Args:
            query (str): The query to search for.

        Returns:
            str: The search results as a formatted string.
        """
        def _sync_search(q: str):
            ddgs = DDGS()
            results = list(ddgs.text(q, max_results=5))
            # Format results as a readable string
            formatted_results = []
            for i, result in enumerate(results, 1):
                if isinstance(result, dict):
                    title = result.get("title", "")
                    body = result.get("body", "")
                    formatted_results.append(f"{i}. {title}\n{body}")
                else:
                    formatted_results.append(f"{i}. {result}")
            return "\n\n".join(formatted_results) if formatted_results else "No results found."
        
        # Run the synchronous search in a thread pool
        result = await asyncio.to_thread(_sync_search, query)
        return result

    yield FunctionInfo.from_fn(_search, description=_search.__doc__)