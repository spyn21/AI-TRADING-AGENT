from __future__ import annotations

import sys
from pathlib import Path

from fastapi import FastAPI, Query
from fastapi.responses import HTMLResponse

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from agent.orchestrator import TradingResearchAgent
from output.report_formatter import render_markdown

app = FastAPI(title="Trading Research Agent Web Demo")
agent = TradingResearchAgent()

@app.get("/", response_class=HTMLResponse)
def homepage() -> str:
    return """
    <html>
        <head>
            <title>Trading Research Agent</title>
            <style>
                body { font-family: Arial, sans-serif; margin: 40px; }
                input, button { padding: 8px 12px; font-size: 1rem; }
                form { margin-bottom: 24px; }
                pre { background: #f4f4f4; padding: 16px; border-radius: 8px; }
                a { color: #1a73e8; }
            </style>
        </head>
        <body>
            <h1>Trading Research Agent</h1>
            <p>Enter a ticker symbol to generate a trade idea.</p>
            <form action="/run" method="get">
                <label for="ticker">Ticker:</label>
                <input id="ticker" name="ticker" type="text" value="AAPL" />
                <button type="submit">Run Demo</button>
            </form>
            <p>Use the API endpoint at <a href="/api/trade?ticker=AAPL">/api/trade?ticker=AAPL</a>.</p>
        </body>
    </html>
    """

@app.get("/run", response_class=HTMLResponse)
def run_demo(ticker: str = Query("AAPL", title="Ticker Symbol"), market_file: str | None = None, news_file: str | None = None) -> str:
    idea = agent.run(ticker, market_file=market_file, news_file=news_file)
    report = render_markdown(idea)
    return f"""
    <html>
        <head>
            <title>Trade Idea for {ticker}</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 40px; }}
                pre {{ background: #f4f4f4; padding: 16px; border-radius: 8px; white-space: pre-wrap; }}
                a {{ color: #1a73e8; }}
            </style>
        </head>
        <body>
            <h1>Trade Idea for {ticker}</h1>
            <a href="/">Back</a>
            <pre>{report}</pre>
        </body>
    </html>
    """

@app.get("/api/trade")
def api_trade(ticker: str = Query("AAPL", title="Ticker Symbol"), market_file: str | None = None, news_file: str | None = None) -> dict:
    idea = agent.run(ticker, market_file=market_file, news_file=news_file)
    return idea.model_dump()

if __name__ == "__main__":
    import uvicorn

    uvicorn.run("web:app", host="127.0.0.1", port=8000, reload=True)
