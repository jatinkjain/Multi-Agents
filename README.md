# Multi-Agent Technical Assistant

A LangGraph-based AI assistant that routes technical queries to specialized agents and combines their outputs when needed. The Coding Agent uses a custom **MCP tool** to check the syntax of the code it writes. The app is served with **FastAPI** and runs on **AWS EC2** in Docker.

**Live demo:** http://54.66.196.68:8001


## Features

* **Knowledge Agent:** explains technical concepts
* **Coding Agent:** writes and debugs code
* **Smart Routing:** classifies a query as `knowledge`, `coding` or `both`
* **Parallel Execution:** runs both agents together when a query needs an explanation and code
* **Result Aggregation:** combines the answers into one response
* **MCP Tool:** the Coding Agent checks Python code with a custom MCP server
* **FastAPI backend** with a simple chat page
* **Docker** and **GitHub Actions CI**


## Workflow

```text
User Query -> Router -> Knowledge Agent and/or Coding Agent -> Aggregator -> Final Answer
                                          |
                                          +-> MCP tool: check_python_syntax
```

When both agents are needed, they run in parallel before their results are combined.


## MCP Tools

`mcp_server.py` is a small MCP server with two tools:

| Tool                   | What it does                              |
|------------------------|-------------------------------------------|
| `check_python_syntax`  | Checks if Python code has a syntax error  |
| `get_current_time`     | Returns the current date and time         |

The Coding Agent finds the Python code in its answer, calls `check_python_syntax` through `mcp_client.py`, and adds the result to the response.


## Tech Stack

* Python, LangGraph, LangChain
* Groq (LLM)
* MCP (Model Context Protocol)
* FastAPI, Uvicorn
* Docker, GitHub Actions
* AWS EC2


## Project Structure

```text
Multi-Agents/
├── .github/workflows/ci.yml
├── Agents/
│   ├── knowledge_agent.py
│   └── coding_agent.py
├── Graph/
│   ├── state.py
│   └── workflow.py
├── static/
│   └── index.html
├── app.py            # FastAPI app
├── router.py         # query router
├── config.py         # LLM setup
├── mcp_server.py     # MCP server (tools)
├── mcp_client.py     # calls the MCP tools
├── test_mcp.py       # test for the MCP server
├── main.py           # terminal version
├── Dockerfile
└── requirements.txt
```


## Run Locally

1. Clone the repo and install packages:

```bash
git clone https://github.com/jatinkjain/Multi-Agents.git
cd Multi-Agents
pip install -r requirements.txt
```

2. Create a `.env` file:

```text
GROQ_API_KEY=your_key_here
```

3. Start the server:

```bash
uvicorn app:app --reload
```

4. Open http://127.0.0.1:8000



## Run with Docker

```bash
docker build -t multi-agent-api .
docker run -p 8000:8000 -e GROQ_API_KEY=your_key_here multi-agent-api
```


## Deployment

* Runs in a Docker container on an **AWS EC2** instance.
* GitHub Actions checks the code and builds the Docker image on every push.


## Author

**Jatin Kumar Jain**
