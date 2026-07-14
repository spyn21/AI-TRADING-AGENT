from __future__ import annotations

import sys
from pathlib import Path

from fastapi import FastAPI, Query
from fastapi.responses import HTMLResponse
from html import escape

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from agent.orchestrator import TradingResearchAgent
from output.report_formatter import render_markdown

app = FastAPI(title="Trading Research Agent Web Demo")
agent = TradingResearchAgent()

def page(title: str, body: str) -> str:
    return f"""
    <!doctype html>
    <html lang="en">
      <head>
        <meta charset="utf-8" />
        <meta name="viewport" content="width=device-width, initial-scale=1" />
        <title>{escape(title)} | SignalDesk</title>
        <style>
          :root {{
            color-scheme: dark;
            --bg: #090d18;
            --panel: rgba(21, 29, 49, .86);
            --panel-soft: #151e33;
            --line: rgba(181, 199, 237, .15);
            --text: #f4f7ff;
            --muted: #9ba9c7;
            --accent: #6d8cff;
            --accent-strong: #aebdff;
            --green: #55d6a3;
            --amber: #ffc66c;
            --red: #ff8192;
          }}
          * {{ box-sizing: border-box; }}
          body {{
            margin: 0; min-height: 100vh; color: var(--text); font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
            background: radial-gradient(circle at 15% 0%, #1c2d68 0, transparent 32rem), radial-gradient(circle at 96% 22%, #173e55 0, transparent 26rem), var(--bg);
          }}
          a {{ color: inherit; }}
          .shell {{ max-width: 1180px; margin: auto; padding: 28px 24px 48px; }}
          .topbar {{ display: flex; align-items: center; justify-content: space-between; gap: 20px; padding-bottom: 34px; }}
          .brand {{ display: flex; gap: 12px; align-items: center; font-weight: 750; letter-spacing: -.03em; text-decoration: none; font-size: 1.15rem; }}
          .mark {{ display: grid; place-items: center; width: 35px; height: 35px; border-radius: 11px; color: #081020; background: linear-gradient(135deg, #9cb0ff, #54e0b3); box-shadow: 0 8px 25px rgba(88, 133, 255, .28); }}
          .status {{ display: flex; align-items: center; gap: 8px; color: var(--muted); font-size: .84rem; }}
          .dot {{ width: 8px; height: 8px; border-radius: 50%; background: var(--green); box-shadow: 0 0 0 4px rgba(85, 214, 163, .12); }}
          .hero {{ display: grid; grid-template-columns: minmax(0, 1.45fr) minmax(280px, .8fr); gap: 22px; margin-bottom: 24px; }}
          .panel {{ background: var(--panel); border: 1px solid var(--line); border-radius: 20px; box-shadow: 0 20px 70px rgba(0,0,0,.22); }}
          .hero-copy {{ padding: 43px; }}
          .eyebrow {{ color: var(--accent-strong); font-size: .78rem; font-weight: 750; letter-spacing: .13em; text-transform: uppercase; }}
          h1 {{ margin: 13px 0 14px; max-width: 670px; font-size: clamp(2.15rem, 5vw, 4rem); line-height: 1.02; letter-spacing: -.065em; }}
          .lead {{ max-width: 590px; margin: 0; color: var(--muted); line-height: 1.65; }}
          .search {{ display: flex; gap: 10px; margin-top: 30px; padding: 7px; border: 1px solid var(--line); background: rgba(4, 8, 18, .44); border-radius: 14px; }}
          input {{ min-width: 0; flex: 1; border: 0; outline: 0; color: var(--text); font-size: 1rem; font-weight: 650; text-transform: uppercase; background: transparent; padding: 10px 13px; }}
          button {{ border: 0; border-radius: 10px; cursor: pointer; padding: 12px 18px; color: #071024; font: inherit; font-weight: 800; background: linear-gradient(135deg, #aebdff, #65e2b7); transition: transform .18s ease, filter .18s ease; }}
          button:hover {{ transform: translateY(-1px); filter: brightness(1.06); }}
          .hero-aside {{ padding: 29px; display: flex; flex-direction: column; justify-content: space-between; min-height: 300px; background: linear-gradient(165deg, rgba(61, 86, 164, .25), rgba(20, 31, 53, .75)); }}
          .mini-label {{ color: var(--muted); font-size: .8rem; }}
          .hero-aside strong {{ display: block; margin-top: 8px; font-size: 1.8rem; letter-spacing: -.05em; }}
          .bars {{ display: flex; align-items: flex-end; height: 82px; gap: 8px; margin-top: 22px; }}
          .bar {{ flex: 1; min-width: 8px; border-radius: 99px; background: linear-gradient(180deg, #9bb0ff, #546ee2); opacity: .9; }}
          .note {{ margin-top: 15px; color: var(--muted); font-size: .8rem; line-height: 1.45; }}
          .features {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px; }}
          .feature {{ padding: 20px; }}
          .feature b {{ display: block; margin: 10px 0 7px; }}
          .feature p {{ color: var(--muted); font-size: .9rem; line-height: 1.5; margin: 0; }}
          .icon {{ color: var(--accent-strong); font-size: 1.2rem; }}
          .result-head {{ display: flex; justify-content: space-between; align-items: flex-start; gap: 20px; padding: 33px 34px 22px; border-bottom: 1px solid var(--line); }}
          .result-head h1 {{ font-size: 2.2rem; margin: 6px 0 0; }}
          .back {{ color: var(--muted); font-size: .9rem; text-decoration: none; }}
          .back:hover {{ color: var(--text); }}
          .badge {{ display: inline-flex; align-items: center; padding: 7px 10px; border-radius: 999px; font-size: .78rem; font-weight: 800; letter-spacing: .06em; text-transform: uppercase; }}
          .long {{ color: var(--green); background: rgba(85,214,163,.12); }} .short {{ color: var(--red); background: rgba(255,129,146,.12); }} .medium {{ color: var(--amber); background: rgba(255,198,108,.12); }}
          .metrics {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 1px; background: var(--line); }}
          .metric {{ padding: 23px 25px; background: var(--panel-soft); }}
          .metric span {{ display: block; color: var(--muted); font-size: .78rem; margin-bottom: 8px; }}
          .metric strong {{ font-size: 1.22rem; letter-spacing: -.03em; }}
          .result-body {{ display: grid; grid-template-columns: 1.3fr .7fr; gap: 18px; padding: 22px; }}
          .card {{ padding: 24px; border-radius: 14px; background: rgba(8, 13, 26, .36); border: 1px solid var(--line); }}
          .card h2 {{ font-size: .92rem; margin: 0 0 12px; }}
          .card p {{ color: var(--muted); margin: 0; line-height: 1.65; }}
          .disclaimer {{ margin: 18px 3px 0; color: var(--muted); font-size: .78rem; text-align: center; line-height: 1.5; }}
          @media (max-width: 720px) {{ .shell {{ padding: 18px 16px 35px; }} .topbar {{ padding-bottom: 21px; }} .hero, .result-body {{ grid-template-columns: 1fr; }} .hero-copy {{ padding: 29px 24px; }} .hero-aside {{ min-height: auto; }} .features {{ grid-template-columns: 1fr; }} .metrics {{ grid-template-columns: 1fr 1fr; }} .result-head {{ padding: 25px 23px 19px; }} }}
        </style>
      </head>
      <body><main class="shell">{body}</main></body>
    </html>
    """


def header() -> str:
    return """<header class="topbar"><a class="brand" href="/"><span class="mark">↗</span>SignalDesk</a><span class="status"><span class="dot"></span>Research mode</span></header>"""

@app.get("/", response_class=HTMLResponse)
def homepage() -> str:
    body = f"""{header()}
    <section class="hero">
      <div class="panel hero-copy"><div class="eyebrow">Decision-support workspace</div><h1>Turn market signals into a clear research brief.</h1><p class="lead">Explore a ticker, combine price momentum with news sentiment, and receive a structured trade idea for human review.</p>
      <form class="search" action="/run" method="get"><input id="ticker" name="ticker" type="text" value="AAPL" maxlength="12" aria-label="Ticker symbol" placeholder="Enter ticker, e.g. AAPL" /><button type="submit">Analyze ticker →</button></form></div>
      <aside class="panel hero-aside"><div><span class="mini-label">Latest workspace status</span><strong>Ready to research</strong><div class="bars"><i class="bar" style="height:33%"></i><i class="bar" style="height:54%"></i><i class="bar" style="height:40%"></i><i class="bar" style="height:74%"></i><i class="bar" style="height:62%"></i><i class="bar" style="height:92%"></i></div></div><p class="note">Designed for research and review. This tool never places orders.</p></aside>
    </section>
    <section class="features"><article class="panel feature"><span class="icon">◈</span><b>Market context</b><p>Reviews recent OHLCV-style pricing data and short-term momentum.</p></article><article class="panel feature"><span class="icon">◌</span><b>News signal</b><p>Summarizes headline sentiment as one input to the research idea.</p></article><article class="panel feature"><span class="icon">✓</span><b>Risk guardrails</b><p>Applies deterministic position and stop-loss constraints before showing a result.</p></article></section>
    <p class="disclaimer">Educational research only. Not investment advice. Always validate data and make independent decisions.</p>"""
    return page("Trading Research", body)

@app.get("/run", response_class=HTMLResponse)
def run_demo(ticker: str = Query("AAPL", title="Ticker Symbol"), market_file: str | None = None, news_file: str | None = None) -> str:
    ticker = ticker.upper().strip()
    idea = agent.run(ticker, market_file=market_file, news_file=news_file)
    direction_class = "long" if idea.direction == "long" else "short"
    body = f"""{header()}<section class="panel"><div class="result-head"><div><a class="back" href="/">← New analysis</a><div class="eyebrow" style="margin-top:20px">Research brief</div><h1>{escape(idea.ticker)}</h1></div><div><span class="badge {direction_class}">{escape(idea.direction)} bias</span><span class="badge medium" style="margin-left:6px">{escape(idea.risk_level)} risk</span></div></div>
      <div class="metrics"><div class="metric"><span>Entry price</span><strong>${idea.entry_price:,.2f}</strong></div><div class="metric"><span>Stop loss</span><strong>${idea.stop_loss:,.2f}</strong></div><div class="metric"><span>Take profit</span><strong>${idea.take_profit:,.2f}</strong></div><div class="metric"><span>Confidence</span><strong>{idea.confidence:.0%}</strong></div></div>
      <div class="result-body"><article class="card"><h2>Research rationale</h2><p>{escape(idea.rationale)}</p></article><article class="card"><h2>Suggested position size</h2><p><strong style="font-size:1.45rem;color:var(--text)">${idea.size:,.2f}</strong><br />Constrained by the configured risk guardrails.</p></article></div></section><p class="disclaimer">Educational research only. This is not financial advice or an instruction to trade.</p>"""
    return page(f"{idea.ticker} Research Brief", body)

@app.get("/api/trade")
def api_trade(ticker: str = Query("AAPL", title="Ticker Symbol"), market_file: str | None = None, news_file: str | None = None) -> dict:
    idea = agent.run(ticker, market_file=market_file, news_file=news_file)
    return idea.model_dump()

if __name__ == "__main__":
    import uvicorn

    uvicorn.run("web:app", host="127.0.0.1", port=8000, reload=True)
