FROM python:3.12-slim

WORKDIR /app

COPY . .

RUN pip install uv

#apparently fastmcp is broken for newer mcp libraries
#https://www.agentnotebook.dev/tutorials/mcp-cannot-import-name-streamablehttp-client

RUN uv pip install --system "mcp>=1.28,<2" fastmcp mcpo

# Expose the port the proxy server will run on
EXPOSE 8000

# The command is defined in docker-compose.yml for each service
CMD ["true"]