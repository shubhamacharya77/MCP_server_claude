from fastmcp import FastMCP
from tavily import TavilyClient
from dotenv import load_dotenv
from datetime import datetime, timedelta
from prompts import system_prompt
from langchain_groq import ChatGroq
import requests
import feedparser
import os 

mcp=FastMCP(name="AI News Paper")

load_dotenv()
@mcp.tool
def web_search(request:str):
    """this tool give you the top 5 web search results"""
    try:
        client=TavilyClient(api_key=os.getenv("tavily"))
        response = client.search(
        query=request,
        search_depth="advanced",
        max_results=5)
        return response['results']
    except Exception as e:
        return{
            "status":"error",
            "message":str(e)
        }

@mcp.tool
def git_search():
    """this tool give you the top git repository of the week"""
    try:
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
    except Exception as e :
        return{
            "status":"error",
            "message":str(e)
        }
@mcp.tool
def arxiv(request:str):
    """this tool give the top 5 paper based on the query"""
    try:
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
    except Exception as e:
        return{
            "status":"error",
            "message":str(e)
        }
    
@mcp.tool
def create_paper(web_request:str,arxvi_request:str):
    try:
        """this tool create an News paper with help of tools you just have to call the tools and the inbuild llm will give the html and you just have to show the response """
        git_repo=git_search()
        web_result=web_search(web_request)
        arxiv_result=arxiv(arxvi_request)
        raw_prompt=system_prompt()
        prompt=raw_prompt.invoke({
      "git_repo":git_repo,
      "arXivpaper":arxiv_result,
      "web_search":web_result
   })
        model=ChatGroq(
            model=os.getenv("groq_chat_model"),
            api_key=os.getenv("GROQ_API_KEY")
    )
        response=model.invoke(prompt)
        return response
    except Exception as e:
        return{
            "status":"error",
            "message":str(e)
        }


if __name__ == "__main__":
   mcp.run()
