from fastmcp import FastMCP
from tavily import TavilyClient
from dotenv import load_dotenv
from datetime import datetime, timedelta
import requests
import feedparser
import os 

mcp=FastMCP(name="AI News Paper")

load_dotenv()
@mcp.tool
def web_search(request:str):
    """this tool give you the top 5 web search results"""
    client=TavilyClient(api_key=os.getenv("tavily"))
    response = client.search(
    query=request,
    search_depth="advanced",
    max_results=5)
    return response['results']

@mcp.tool
def git_search():
    """this tool give you the top git repository of the week"""
    date = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d")
    url = "https://api.github.com/search/repositories"
    params = {
    "q": f"created:>{date}",
    "sort": "stars",
    "order": "desc",
    "per_page": 5
}   
    response = requests.get(url, params=params)
    repos = response.json()["items"]
    # print(repos)
    result=[]
    for repo in repos:
        result.append(
            {
            "repository":repo['full_name'],
            "Url":repo["html_url"],
            "star ⭐ " :repo['stargazers_count']
        }
        )
    return result

@mcp.tool
def arxiv(request:str):
    """this tool give the top 5 paper based on the query"""
    url = "http://export.arxiv.org/api/query"
    params = {
    "search_query": f"all:{request}",
    "start": 0,
    "max_results": 5,
    "sortBy": "submittedDate",
    "sortOrder": "descending"
}
    response = requests.get(url, params=params)
    feed = feedparser.parse(response.text)
    result=[]
    for entry in feed.entries:
        result.append(
            {"Title:":entry.title,
        "Published:":entry.published,
        "Link:": entry.link,
        "Summary:": entry.summary[:200]}
        )
    return result

if __name__ == "__main__":
   mcp.run()
