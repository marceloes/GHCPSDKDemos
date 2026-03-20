# GitHub Copilot SDK – Python Demo

A collection of Python examples demonstrating the [GitHub Copilot SDK](https://github.com/github/copilot-sdk), including basic usage, streaming responses, custom tools, event handling, MCP server integration, and Azure AI Foundry.

---

## Prerequisites

- Python 3.10+
- A GitHub account with Copilot access
- [uv](https://docs.astral.sh/uv/) (recommended) or pip

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Examples

### `main.py` — Basic usage

Creates a `CopilotClient`, opens a session, sends a prompt, and prints the response.

```bash
python main.py
```

---

### `streaming_response.py` — Streaming responses

Demonstrates receiving streamed `ASSISTANT_MESSAGE_DELTA` events and printing them token-by-token as they arrive.

```bash
python streaming_response.py
```

---

### `events.py` — Event handling

Shows how to subscribe and unsubscribe to session events using `session.on()`, and how to handle specific event types like `SESSION_IDLE` and `ASSISTANT_MESSAGE`.

```bash
python events.py
```

---

### `custom_tool.py` — Custom tool definition

Defines a custom `get_weather` tool using `@define_tool` and [Pydantic](https://docs.pydantic.dev/) for parameter validation. The tool fetches live weather data from [wttr.in](https://wttr.in) and is registered with the session.

```bash
python custom_tool.py
```

---

### `interactive_assistant.py` — Interactive weather assistant

A REPL-style chat assistant with a registered weather tool and streaming output. Type `exit` to quit.

```bash
python interactive_assistant.py
```

---

### `demo_mcp_server.py` — Local MCP server (FastMCP)

Runs a local [Model Context Protocol (MCP)](https://github.com/github/copilot-sdk/blob/main/docs/mcp/overview.md) server on port `4321` using [FastMCP](https://gofastmcp.com). Exposes three tools: `add`, `get_secret_word`, and `get_current_weather`.

```bash
python demo_mcp_server.py
```

---

### `mcp_server_example.py` — MCP server integration

Connects a Copilot session to both a **local** MCP server (`localhost:4321`) and the **remote GitHub MCP server** (`api.githubcopilot.com/mcp/`). Requires `demo_mcp_server.py` to be running locally.

```bash
# Terminal 1 – start the local MCP server
python demo_mcp_server.py

# Terminal 2 – run the example
python mcp_server_example.py
```

---

### `ai_foundry.py` — Azure AI Foundry integration

Uses `DefaultAzureCredential` to connect to an Azure-hosted model (Azure OpenAI / AI Foundry) instead of the default GitHub-hosted model.

Update `FOUNDRY_MODEL_URL` with your Azure endpoint before running:

```bash
python ai_foundry.py
```

---

## References & Documentation

| Resource | Link |
|---|---|
| GitHub Copilot SDK | https://github.com/github/copilot-sdk |
| Getting Started | https://github.com/github/copilot-sdk/blob/main/docs/getting-started.md |
| MCP Overview | https://github.com/github/copilot-sdk/blob/main/docs/mcp/overview.md |
| BYOK (Bring Your Own Key) | https://github.com/github/copilot-sdk/blob/main/docs/auth/byok.md |
| GitHub Copilot CLI Setup | https://docs.github.com/en/copilot/how-tos/copilot-cli/set-up-copilot-cli/install-copilot-cli |
| FastMCP | https://gofastmcp.com |
| Azure Identity SDK | https://learn.microsoft.com/en-us/python/api/azure-identity/azure.identity.defaultazurecredential |
| Pydantic | https://docs.pydantic.dev |
| wttr.in (weather API) | https://wttr.in/:help |
