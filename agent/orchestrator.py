from __future__ import annotations

from pathlib import Path

from ingestion.market_data import fetch_ohlcv
from ingestion.news_feed import fetch_news
from ingestion.local_loader import load_market_file, load_news_file
from ingestion.normalize import normalize_market_data, normalize_news
from knowledge.chunker import chunk_texts
from knowledge.vector_store import VectorStore
from signals.synthesis import build_trade_signal
from risk.position_sizing import size_position
from risk.guardrails import validate_trade_idea
from output.schema import TradeIdea


class TradingResearchAgent:
    """Minimal orchestration loop for a research-first trading agent."""

    def __init__(self, prompt_path: str | None = None) -> None:
        self.vector_store = VectorStore()
        self.prompt_path = prompt_path or str(Path(__file__).resolve().parent / "prompts" / "orchestrator_system_prompt.md")
        self.system_prompt = self._load_prompt()

    def _load_prompt(self) -> str:
        path = Path(self.prompt_path)
        if path.exists():
            return path.read_text(encoding="utf-8")
        return "You are a trading research assistant."

    def run(self, ticker: str, market_file: str | None = None, news_file: str | None = None) -> TradeIdea:
        # Load market rows either from a local file (if provided) or from the default fetcher
        if market_file:
            market_rows_raw = load_market_file(market_file, ticker=ticker)
        else:
            market_rows_raw = fetch_ohlcv(ticker)

        # Load news items either from a local file (if provided) or from the default fetcher
        if news_file:
            news_items_raw = load_news_file(news_file, ticker=ticker)
        else:
            news_items_raw = fetch_news(ticker)

        market_rows = normalize_market_data(market_rows_raw)
        news_items = normalize_news(news_items_raw)

        chunks = chunk_texts(news_items + market_rows)
        self.vector_store.build(chunks)
        context = self.vector_store.search(ticker, top_k=3)

        signal = build_trade_signal(market_rows, news_items, context)
        size = size_position(account_value=100_000.0, risk_per_trade=0.01, stop_distance=2.0, entry_price=signal["entry_price"])
        idea = TradeIdea(
            ticker=ticker,
            direction=signal["direction"],
            entry_price=signal["entry_price"],
            stop_loss=signal["stop_loss"],
            take_profit=signal["take_profit"],
            confidence=signal["confidence"],
            size=size,
            rationale=signal["rationale"],
            risk_level=signal["risk_level"],
        )
        idea = validate_trade_idea(idea)
        return idea
