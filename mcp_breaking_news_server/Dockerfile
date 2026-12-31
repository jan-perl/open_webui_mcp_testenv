FROM python:3.12-slim

WORKDIR /app

COPY . .

RUN pip install uv

RUN uv pip install "mcp<2.0" --system fastmcp mcpo

# Expose the port the proxy server will run on
EXPOSE 8000

# The command is defined in docker-compose.yml for each service
CMD ["true"]