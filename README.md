# Semantic Kernel Agent Magentic Orchestration

A demonstration of Microsoft's Semantic Kernel Magentic orchestration system using Azure OpenAI services. This project showcases how to create and coordinate multiple AI agents to solve complex tasks through collaborative multi-agent workflows.

## Overview

This project implements a **Magentic orchestration** with two specialized agents:
- **Research Agent**: Performs web searches and information gathering
- **Coder Agent**: Executes code analysis and computational tasks

The system uses Azure OpenAI's GPT-4o model with a sophisticated manager that coordinates agent interactions to solve complex, multi-step problems.

## What is Magentic?

Magentic One is Microsoft's generalist multi-agent system for solving complex tasks. It orchestrates multiple specialized agents to work together, each contributing their unique capabilities to complete sophisticated workflows.

**Learn more**: [Magentic One Research Article](https://www.microsoft.com/en-us/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks/)

## Features

- **Multi-Agent Orchestration**: Coordinates multiple AI agents with different specializations
- **Azure OpenAI Integration**: Uses Azure OpenAI services with GPT-4o deployment
- **Intelligent Task Distribution**: Automatically routes tasks to appropriate agents
- **Real-time Agent Communication**: Observes and logs agent interactions
- **Fallback Mechanisms**: Graceful handling of service unavailability
- **Structured Output**: Supports complex reasoning and structured responses

## Prerequisites

- Python 3.8 or higher
- Azure OpenAI subscription with GPT-4o deployment
- Valid Azure OpenAI API key and endpoint

## Installation

1. **Clone the repository**:
   ```powershell
   git clone <your-repository-url>
   cd Semantic-Kernel-Agent-Magentic-Orchestration
   ```

2. **Create and activate virtual environment**:
   ```powershell
   python -m venv labenv
   .\labenv\Scripts\activate
   ```

3. **Install dependencies**:
   ```powershell
   pip install semantic-kernel==1.37.0
   pip install azure-ai-agents==1.2.0b4
   pip install azure-identity==1.25.0
   pip install openai==1.108.1
   pip install aiohttp==3.12.15
   pip install python-dotenv==1.1.1
   ```

## Configuration

### Azure OpenAI Setup

1. **Update Azure OpenAI Configuration** in `app.py`:
   ```python
   AZURE_OPENAI_CONFIG = {
       "deployment_name": "your-gpt-4o-deployment-name",
       "endpoint": "https://your-resource.openai.azure.com/",
       "api_key": "your-api-key-here",
   }
   ```

2. **Required Azure OpenAI Resources**:
   - GPT-4o deployment (supports structured output)
   - Valid API key with appropriate permissions
   - Accessible endpoint URL

### Environment Variables (Optional)

For better security, consider using environment variables:
```powershell
$env:AZURE_OPENAI_ENDPOINT="https://your-resource.openai.azure.com/"
$env:AZURE_OPENAI_API_KEY="your-api-key"
$env:AZURE_OPENAI_DEPLOYMENT="your-deployment-name"
```

## Usage

### Basic Execution

Run the sample orchestration:
```powershell
python app.py
```

### Sample Task

The application includes a comprehensive example task that demonstrates the agents' capabilities:

> *"I am preparing a report on the energy efficiency of different machine learning model architectures. Compare the estimated training and inference energy consumption of ResNet-50, BERT-base, and GPT-2 on standard datasets..."*

### Expected Output

The orchestration will:
1. **Research Agent** gathers information about ML model energy consumption
2. **Coder Agent** performs calculations and creates comparison tables
3. **Manager** coordinates the workflow and synthesizes results
4. **Final Report** with energy efficiency recommendations

## Project Structure

```
Semantic-Kernel-Agent-Magentic-Orchestration/
├── app.py                 # Main application with Magentic orchestration
├── labenv/               # Virtual environment
│   ├── Scripts/          # Activation scripts
│   └── Lib/             # Installed packages
└── README.md            # This file
```

## Core Components

### Agents

- **ResearchAgent**: `ChatCompletionAgent` specialized for information gathering
- **CoderAgent**: `OpenAIAssistantAgent` with code interpreter capabilities (with fallback)

### Orchestration

- **MagenticOrchestration**: Manages agent coordination
- **StandardMagenticManager**: Handles task distribution and workflow
- **InProcessRuntime**: Executes the orchestration pipeline

### Key Features

- **Structured Output**: Supports complex reasoning with structured responses
- **Error Handling**: Comprehensive error handling with fallback mechanisms
- **Logging**: Real-time agent communication monitoring
- **Flexibility**: Easy to add or modify agents

## Customization

### Adding New Agents

```python
async def agents() -> list[Agent]:
    # Add your custom agent
    custom_agent = ChatCompletionAgent(
        name="CustomAgent",
        description="Your agent description",
        instructions="Detailed instructions for the agent",
        service=azure_openai_service,
    )
    
    return [research_agent, coder_agent, custom_agent]
```

### Modifying Tasks

Replace the task string in the `main()` function with your custom prompt:

```python
orchestration_result = await magentic_orchestration.invoke(
    task="Your custom complex task here...",
    runtime=runtime,
)
```

## Troubleshooting

### Common Issues

1. **Azure OpenAI Configuration**:
   - Verify endpoint URL format
   - Check API key validity
   - Ensure GPT-4o deployment exists

2. **Model Compatibility**:
   - Magentic manager requires structured output support
   - Use GPT-4o or compatible models

3. **OpenAI Assistant Fallback**:
   - If OpenAI Assistant creation fails, the system automatically falls back to ChatCompletionAgent

### Error Messages

- **"Error during orchestration"**: Check Azure OpenAI configuration
- **"Could not create OpenAI Assistant agent"**: Normal fallback behavior
- **Connection errors**: Verify network connectivity and endpoint accessibility

## Dependencies

Key packages and versions:
- `semantic-kernel==1.37.0` - Core Semantic Kernel framework
- `azure-ai-agents==1.2.0b4` - Azure AI agent capabilities
- `openai==1.108.1` - OpenAI API integration
- `azure-identity==1.25.0` - Azure authentication
- `aiohttp==3.12.15` - Async HTTP client

See the full package list by running `pip list` in your activated environment.

## Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes and test thoroughly
4. Commit your changes: `git commit -m 'Add feature description'`
5. Push to the branch: `git push origin feature-name`
6. Submit a pull request

## License

This project follows Microsoft's licensing terms for Semantic Kernel. Please refer to the original Semantic Kernel repository for license details.

## Resources

- [Semantic Kernel Documentation](https://learn.microsoft.com/en-us/semantic-kernel/)
- [Magentic One Research](https://www.microsoft.com/en-us/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks/)
- [Azure OpenAI Service](https://azure.microsoft.com/en-us/products/ai-services/openai-service)
- [GitHub: Semantic Kernel](https://github.com/microsoft/semantic-kernel)

## Support

For issues related to:
- **Semantic Kernel**: Check the [official GitHub repository](https://github.com/microsoft/semantic-kernel)
- **Azure OpenAI**: Consult [Azure documentation](https://docs.microsoft.com/en-us/azure/cognitive-services/openai/)
- **This Project**: Open an issue in this repository

---

*Built with Microsoft Semantic Kernel and Azure OpenAI*
