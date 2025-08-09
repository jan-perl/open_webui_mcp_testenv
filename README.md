# Supercharge Your LLMs: Connect Your Custom MCP Server with Open WebUI and Ollama 🚀

This repository provides a Docker Compose setup for Open WebUI and Ollama, designed to showcase the integration of 
custom news source using the Model Context Protocol (MCP). This project is a great starting point for developers who 
want to extend their LLMs with custom functionality, such as fetching live data, accessing local files, or executing specific scripts.

## ✨ Features
**Open WebUI & Ollama**: A ready-to-run environment for a powerful, local AI chat interface and a local LLM runtime.

**Custom MCP Server**: Demonstrates how to deploy a custom MCP server that can be called by your LLM.

**Dockerized Setup**: A single docker-compose up command handles the entire setup, including all services and dependencies.

**Examples Included**:

- Breaking News Server: A custom server that provides "breaking news" as a starting point for real-world APIs.
- Time Server: An external MCP server for fetching local time.


#### Prerequisites
You need the following software installed on your machine:

- **Docker**: The platform for running containerized applications.

- **Docker Compose**: A tool for defining and running multi-container Docker applications.


## 🏗️ Project Architecture

The system is composed of four main services, running in a single Docker network:

1. **[open-webui](https://openwebui.com/)** an llm interface.
2. **[ollama](https://ollama.com/)** for running llm locally. 
3. **mcp-breaking-news-server** a custom mcp server serving breaking news.
4. **mcp-time-server** an external mcp time server.

## 🚀 Getting Started
Follow these simple steps from your terminal to get the project up and running.

1. 💻 Clone the repository:

```
git clone https://github.com/filipzupancic/zupai_open_webui_mcp
cd zupai_open_webui_mcp
```

2. 🛠️ Build and start all services:

```
docker compose up --build -d
```

This single command will build our rag-api Docker image, and then start all four services (ollama, open-webui, mcp-breaking-news-server, mcp-time-server) in detached mode (-d).

3. 💯 Pull the LLM Models:

Next, we'll pull the large language model into Ollama container.

```
# Pull the LLM for inference (e.g., a larger model)
docker exec ollama ollama pull qwen2.5vl:7b
```

4. 🤖 Configure Open WebUI

- 4.1. Go to http://localhost:8080/ in your browser
- 4.2. Login or create account
- 4.3. Select the llm model you loaded to Ollama
![Pick a model](./img/pick_a_model.png)
- 4.4. Navigate to Settings > Tools and add time and custom mcp servers
![Add tools](./img/add_tools.png)
- 4.5. Once tools were successfully added return to the main chat window and 
you should see two tools appear under chat input bar.
![Available tools](./img/available_tools.png)

5. 🎯 Final result

That's it now you should be able to query information from the custom mcp servers you added.

![Success](./img/success.png)
