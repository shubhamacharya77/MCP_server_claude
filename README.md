AI News Paper (news-paper-mcp)

AI News Paper is a lightweight MCP (Model Context Protocol) server built with FastMCP that provides tools for fetching the latest AI, technology, GitHub, and research updates.

It exposes simple tools for:

Web search
Trending GitHub repositories
Recent arXiv research papers

Features
🔍 Search latest AI and tech news using Tavily
⭐ Fetch trending GitHub repositories from the last 7 days
📚 Search recent arXiv research papers
⚡ Lightweight FastMCP-based server
🔑 Environment-based API key configuration
Project Structure
news-paper-mcp/
│
├── main.py
├── prompts.py
├── requirements.txt
├── pyproject.toml
├── .env
├── claude_config.json
└── README.md
Requirements
Python >= 3.12
Dependencies from requirements.txt or pyproject.toml
Installation
1. Clone the Repository
git clone https://github.com/your-username/news-paper-mcp.git

cd news-paper-mcp
2. Install Dependencies
python -m pip install -r requirements.txt
Environment Variables

Create a .env file in the project root.

Example:

tavily=YOUR_TAVILY_API_KEY

# Optional (recommended)
GITHUB_TOKEN=YOUR_GITHUB_TOKEN

Note:
main.py currently reads the Tavily API key using the environment variable name:

tavily
Running the MCP Server
Using FastMCP (Recommended)
uv run --with fastmcp fastmcp run main.py
Running Directly with Python
python main.py
Available Tools
1. web_search(request: str)

Searches the web using Tavily and returns the top 5 search results.

Example
web_search("latest AI news")
Use Cases
AI news
Technology updates
Market trends
Research discovery
2. git_search()

Fetches trending GitHub repositories created within the last 7 days.

Features
Trending repositories
Recently created projects
Open-source discovery
Notes
Uses GitHub Search API
Unauthenticated requests may hit rate limits
Using GITHUB_TOKEN is recommended
3. arxiv(request: str)

Searches recent arXiv research papers related to a query.

Example
arxiv("large language models")
Features
Recent papers
AI/ML research
Academic paper discovery
Technologies Used
FastMCP
Tavily API
GitHub Search API
arXiv API
Feedparser
Python 3.12
Example Claude Desktop Config

Example claude_config.json:

{
  "AI News Paper": {
    "command": "/Library/Frameworks/Python.framework/Versions/3.12/bin/uv",
    "args": [
      "run",
      "--with",
      "fastmcp",
      "fastmcp",
      "run",
      "/Users/shubham/Desktop/News_paper_mcp/main.py"
    ]
  }
}
Future Improvements
Better error handling
Retry mechanisms for failed requests
Structured response formatting
Caching support
Async request handling
Better logging
Docker support
Web dashboard / UI
Suggestions
Standardize environment variable names:
TAVILY_API_KEY

instead of:

tavily
Add authentication support in GitHub requests
Add pagination support for search results
Improve prompt engineering for AI-generated newspaper layouts
License