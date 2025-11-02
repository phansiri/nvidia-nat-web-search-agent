import logging

from pydantic import Field

from nat.builder.builder import Builder
from nat.builder.framework_enum import LLMFrameworkEnum
from nat.builder.function_info import FunctionInfo
from nat.cli.register_workflow import register_function
from nat.data_models.function import FunctionBaseConfig

from nat.data_models.component_ref import LLMRef, FunctionRef

logger = logging.getLogger(__name__)


class WebSearchAgentFunctionConfig(FunctionBaseConfig, name="web_search_agent"):
    """
    NAT function template. Please update the description.
    """
    llm_ref: LLMRef = Field(description="LLM name to use")
    tools_ref: list[FunctionRef] = Field(default_factory=list, description="List of tool names to use")
    max_iterations: int = Field(default=15, description="Maximum number of iterations to run the agent")
    handle_parsing_errors: bool = Field(default=True, description="Whether to handle parsing errors")
    verbose: bool = Field(default=True, description="Whether to print verbose output")

@register_function(config_type=WebSearchAgentFunctionConfig, framework_wrappers=[LLMFrameworkEnum.LANGCHAIN])
async def web_search_agent_function(_config: WebSearchAgentFunctionConfig, _builder: Builder):

    from langchain import hub
    from langchain.agents import AgentExecutor, create_react_agent
    
    tools = await _builder.get_tools(_config.tools_ref, wrapper_type=LLMFrameworkEnum.LANGCHAIN)
    llm = await _builder.get_llm(_config.llm_ref, wrapper_type=LLMFrameworkEnum.LANGCHAIN)

    prompt = hub.pull("hwchase17/react")

    react_agent = create_react_agent(
        llm=llm,
        tools=tools,
        prompt=prompt,
        stop_sequence=["\nObservation"]
    )

    agent_executor = AgentExecutor(
        agent=react_agent,
        tools=tools,
        **_config.model_dump(include={"max_iterations", "handle_parsing_errors", "verbose"})
    )

    async def _response_fn(input_message: str) -> str:
        response = await agent_executor.ainvoke({"input": input_message, "chat_history": []})

        return response["output"]

    yield FunctionInfo.from_fn(_response_fn)