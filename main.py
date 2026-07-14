from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from agent.orchestrator import TradingResearchAgent
from eval.logging import log_decision
from output.report_formatter import render_markdown
import argparse


def main(ticker: str | None = None) -> None:
    parser = argparse.ArgumentParser(description="Run Trading Research Agent")
    parser.add_argument("ticker", nargs="?", default="AAPL", help="Ticker symbol")
    parser.add_argument("--market-file", dest="market_file", help="Path to local market CSV file")
    parser.add_argument("--news-file", dest="news_file", help="Path to local news JSON/CSV file")
    args = parser.parse_args()

    selected_ticker = ticker or args.ticker
    agent = TradingResearchAgent()
    idea = agent.run(selected_ticker, market_file=args.market_file, news_file=args.news_file)
    report = render_markdown(idea)
    print(report)
    log_decision(Path("artifacts") / "latest_decision.json", idea.model_dump())


if __name__ == "__main__":
    main()
