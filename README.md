# AI News Paper (news-paper-mcp)

Lightweight MCP that exposes three tools to collect recent technical news and research:
- `web_search(request: str)` — top 5 web search results via Tavily.
- `git_search()` — top GitHub repositories created in the last 7 days.
- `arxiv(request: str)` — top 5 recent arXiv papers matching a query.

## Requirements
- Python >= 3.12
- Dependencies listed in `pyproject.toml` / `requirements.txt`

## Setup
1. Install dependencies:
```bash
python -m pip install -r requirements.txt
```
2. Add a `.env` file in the project root with your API keys. Example:
```
tavily=YOUR_TAVILY_API_KEY
# optional for GitHub authenticated requests
GITHUB_TOKEN=YOUR_GITHUB_TOKEN
```
Note: `main.py` currently reads the Tavily key from the env variable named `tavily`.

## Running
Start the MCP server (the project includes a `claude_config.json` example command). Example command used by config:
```bash
uv run --with fastmcp fastmcp run main.py
```
Or run directly with Python if you prefer:
```bash
python main.py
```

## Tools Overview
- `web_search(request)` — uses `tavily.TavilyClient` to fetch search results.
- `git_search()` — calls GitHub search API (unauthenticated by default; may hit rate limits).
- `arxiv(request)` — queries the arXiv API and parses results with `feedparser`.

## Notes & Suggestions
- Consider standardizing env var names (e.g., `TAVILY_API_KEY`) and updating `main.py`.
- Add error handling and retries for network requests.
- Use a `GITHUB_TOKEN` (and read it in `git_search`) to avoid rate limits.
- Populate this README further with examples or expected tool outputs as needed.

## License
Add your preferred license here.

