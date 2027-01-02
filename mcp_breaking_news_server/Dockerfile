FROM python:3.12-slim

RUN pip install uv

#was RUN uv pip install "mcp<2.0" --system fastmcp mcpo
RUN uv pip install --system "mcp>=2" mcpo

# Expose the port the proxy server will run on
EXPOSE 8000

WORKDIR /app

COPY . .

# The command is defined in docker-compose.yml for each service
CMD ["true"]