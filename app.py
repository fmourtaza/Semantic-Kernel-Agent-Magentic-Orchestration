# Copyright (c) Microsoft. All rights reserved.

import asyncio

from semantic_kernel.agents import (
    Agent,
    ChatCompletionAgent,
    MagenticOrchestration,
    OpenAIAssistantAgent,
    StandardMagenticManager,
)
from semantic_kernel.agents.runtime import InProcessRuntime
from semantic_kernel.connectors.ai.open_ai import AzureChatCompletion, OpenAISettings
from semantic_kernel.contents import ChatMessageContent

"""
The following sample demonstrates how to create a Magentic orchestration with two agents:
- A Research agent that can perform web searches
- A Coder agent that can run code using the code interpreter

This version is configured to use Azure OpenAI services.

Read more about Magentic here:
https://www.microsoft.com/en-us/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks/

This sample demonstrates the basic steps of creating and starting a runtime, creating
a Magentic orchestration with two agents and a Magentic manager, invoking the
orchestration, and finally waiting for the results.

The Magentic manager requires a chat completion model that supports structured output.
"""

# Azure OpenAI Configuration
AZURE_OPENAI_CONFIG = {
    "deployment_name": "deployment_name",
    "endpoint": "endpoint",
    "api_key": "api_key",
}


async def agents() -> list[Agent]:
    """Return a list of agents that will participate in the Magentic orchestration.

    Feel free to add or remove agents.
    """
    # Create Azure OpenAI service instance
    azure_openai_service = AzureChatCompletion(
        deployment_name=AZURE_OPENAI_CONFIG["deployment_name"],
        endpoint=AZURE_OPENAI_CONFIG["endpoint"],
        api_key=AZURE_OPENAI_CONFIG["api_key"],
    )
    
    research_agent = ChatCompletionAgent(
        name="ResearchAgent",
        description="A helpful assistant with access to web search. Ask it to perform web searches.",
        instructions=(
            "You are a Researcher. You find information without additional computation or quantitative analysis."
        ),
        # Using Azure OpenAI service instead of OpenAI
        service=azure_openai_service,
    )

    # Create an OpenAI Assistant agent with code interpreter capability
    # Note: For full Azure integration, you might want to replace this with Azure OpenAI Assistant
    # if available, or use a ChatCompletionAgent with Azure OpenAI service
    try:
        client = OpenAIAssistantAgent.create_client()
        code_interpreter_tool, code_interpreter_tool_resources = OpenAIAssistantAgent.configure_code_interpreter_tool()
        definition = await client.beta.assistants.create(
            model=AZURE_OPENAI_CONFIG["deployment_name"],  # Using your deployment name
            name="CoderAgent",
            description="A helpful assistant that writes and executes code to process and analyze data.",
            instructions="You solve questions using code. Please provide detailed analysis and computation process.",
            tools=code_interpreter_tool,
            tool_resources=code_interpreter_tool_resources,
        )
        coder_agent = OpenAIAssistantAgent(
            client=client,
            definition=definition,
        )
    except Exception as e:
        print(f"Warning: Could not create OpenAI Assistant agent: {e}")
        print("Falling back to ChatCompletionAgent with Azure OpenAI...")
        # Fallback to ChatCompletionAgent if OpenAI Assistant is not available
        coder_agent = ChatCompletionAgent(
            name="CoderAgent",
            description="A helpful assistant that writes and executes code to process and analyze data.",
            instructions=(
                "You are a Coder. You solve questions using code and provide detailed analysis and computation process. "
                "When writing code, explain your approach step by step and provide clear outputs."
            ),
            service=azure_openai_service,
        )

    return [research_agent, coder_agent]


def agent_response_callback(message: ChatMessageContent) -> None:
    """Observer function to print the messages from the agents."""
    print(f"**{message.name}**\n{message.content}")


async def main():
    """Main function to run the agents."""
    # Create Azure OpenAI service for the manager
    manager_service = AzureChatCompletion(
        deployment_name=AZURE_OPENAI_CONFIG["deployment_name"],
        endpoint=AZURE_OPENAI_CONFIG["endpoint"],
        api_key=AZURE_OPENAI_CONFIG["api_key"],
    )
    
    try:
        # 1. Create a Magentic orchestration with two agents and a Magentic manager
        # Note, the Standard Magentic manager uses prompts that have been tuned very
        # carefully but it accepts custom prompts for advanced users and scenarios.
        # For even more advanced scenarios, you can subclass the MagenticManagerBase
        # and implement your own manager logic.
        # The standard manager also requires a chat completion model that supports
        # structured output.
        magentic_orchestration = MagenticOrchestration(
            members=await agents(),
            manager=StandardMagenticManager(chat_completion_service=manager_service),
            agent_response_callback=agent_response_callback,
        )

        # 2. Create a runtime and start it
        runtime = InProcessRuntime()
        runtime.start()

        # 3. Invoke the orchestration with a task and the runtime
        orchestration_result = await magentic_orchestration.invoke(
            task=(
                "I am preparing a report on the energy efficiency of different machine learning model architectures. "
                "Compare the estimated training and inference energy consumption of ResNet-50, BERT-base, and GPT-2 "
                "on standard datasets (e.g., ImageNet for ResNet, GLUE for BERT, WebText for GPT-2). "
                "Then, estimate the CO2 emissions associated with each, assuming training on an Azure Standard_NC6s_v3 VM "
                "for 24 hours. Provide tables for clarity, and recommend the most energy-efficient model "
                "per task type (image classification, text classification, and text generation)."
            ),
            runtime=runtime,
        )

        # 4. Wait for the results
        value = await orchestration_result.get()

        print(f"\nFinal result:\n{value}")

        # 5. Stop the runtime when idle
        await runtime.stop_when_idle()
        
    except Exception as e:
        print(f"Error during orchestration: {e}")
        print("This might be due to Azure OpenAI configuration or model compatibility issues.")
        print("Please check:")
        print("1. Your Azure OpenAI endpoint is correct and accessible")
        print("2. Your API key is valid")
        print("3. The gpt-4o deployment exists in your Azure OpenAI resource")
        print("4. The deployment supports the required features for Magentic orchestration")
        
        # Optionally, try a simple test
        print("\nTrying a simple test with the Azure OpenAI service...")
        try:
            from semantic_kernel.contents import ChatMessageContent
            test_message = ChatMessageContent(role="user", content="Hello, can you respond?")
            response = await manager_service.get_chat_message_contents(
                chat_history=[test_message],
                settings=None
            )
            print(f"Simple test successful: {response[0].content if response else 'No response'}")
        except Exception as test_error:
            print(f"Simple test failed: {test_error}")

    """
    Sample output:
    **ResearchAgent**
    Estimating the energy consumption and associated CO₂ emissions for training and inference of ResNet-50, BERT-base...

    **CoderAgent**
    Here is the comparison of energy consumption and CO₂ emissions for each model (ResNet-50, BERT-base, and GPT-2)
    over a 24-hour period:

    | Model     | Training Energy (kWh) | Inference Energy (kWh) | Total Energy (kWh) | CO₂ Emissions (kg) |
    |-----------|------------------------|------------------------|---------------------|---------------------|
    | ResNet-50 | 21.11                  | 0.08232                | 21.19232            | 19.50               |
    | BERT-base | 0.048                  | 0.23736                | 0.28536             | 0.26                |
    | GPT-2     | 42.22                  | 0.35604                | 42.57604            | 39.17               |

    ### Recommendations:
    ...

    Final result:
    Here is the comprehensive report on energy efficiency and CO₂ emissions for ResNet-50, BERT-base, and GPT-2 models
    when trained and inferred on an Azure Standard_NC6s_v3 VM for 24 hours.

    ### Energy Consumption and CO₂ Emissions:

    Based on refined analyses, here are the estimated energy consumption and CO₂ emissions for each model:

    | Model      | Energy (kWh) | CO₂ Emissions West Europe (kg) | CO₂ Emissions Sweden Central (kg) |
    |------------|--------------|--------------------------------|-----------------------------------|
    | ResNet-50  | 5.76         | 0.639                          | 0.086                            |
    | BERT-base  | 9.18         | 1.019                          | 0.138                            |
    | GPT-2      | 12.96        | 1.439                          | 0.194                            |

    ### Recommendations for Energy Efficiency:
    ...
    """


if __name__ == "__main__":
    asyncio.run(main())