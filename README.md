# Trading Research Agent

This repository contains a research-first trading agent that ingests market data and financial news, builds a lightweight knowledge layer over that content, and produces structured trade ideas for human review. It is intentionally non-executing: it never submits orders or connects to a brokerage.

## What it does

- Pulls sample OHLCV-style market data for a ticker
- Pulls synthetic or RSS-style news headlines for a ticker
- Normalizes both streams into a common schema
- Chunks and indexes the text for retrieval
- Builds a simple trade idea from technical and sentiment signals
- Validates the idea through deterministic risk guardrails
- Renders the result as readable markdown

## Project structure

- ingestion/: market data and news collectors plus normalization
- knowledge/: chunking, embeddings, and vector search
- agent/: orchestration loop and tool wrappers
- signals/: trade signal synthesis
- risk/: position sizing and guardrails
- output/: structured schema and human-readable report formatting
- eval/: backtesting and audit logging helpers
- tests/: regression and behavior tests

## Quick start

### 1. Create and activate a virtual environment

On Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

On macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Copy [.env.example](.env.example) to `.env` and fill in any optional secrets you want to use.

```bash
copy .env.example .env
```

The local demo runs without paid APIs by default, so `.env` can stay mostly empty.

### 4. Run the pipeline for a ticker

```bash
python main.py AAPL
```

### 5. Run tests

```bash
python -m pytest -q
```

## Live demo

Run the project as a local web app:

```bash
uvicorn web:app --reload
```

Open your browser at:

- http://127.0.0.1:8000

Use the web form to enter a ticker or call the API directly:

- http://127.0.0.1:8000/api/trade?ticker=AAPL

View the project on GitHub:

https://github.com/spyn21/vscode

Then review the generated output in the browser or the `artifacts/latest_decision.json` file.

## Deploy to Render (recommended)

This repository includes a minimal Dockerfile and `render.yaml` to make deployment to Render straightforward.

Steps:

1. Push this repository to GitHub.
2. Sign in to Render (https://render.com) and create a new Web Service.
3. Connect your GitHub repository, select the `trading-research-agent` folder as the root if needed, and choose "Docker" as the environment.
4. Render will build the Docker image using `Dockerfile` and deploy the service. The app runs using `uvicorn web:app` and listens on the port provided by Render.

Quick commands (local build test):

```bash
docker build -t trading-research-agent .
docker run -p 8000:8000 trading-research-agent
```

After deployment Render provides a public URL; add that link here once available.

### GitHub Actions CI/CD

A workflow is included at `.github/workflows/render-deploy.yml` that:

- runs tests with `pytest`
- builds the Docker image to verify it builds correctly
- triggers a Render deploy via the Render API when the repository secrets `RENDER_API_KEY` and `RENDER_SERVICE_ID` are configured

To enable automatic deploys from GitHub:

1. In your GitHub repository, go to Settings → Secrets and create two repository secrets:
	- `RENDER_API_KEY` (a Render account API key)
	- `RENDER_SERVICE_ID` (the Render service ID for your web service)
2. Push to `main` and the workflow will run and trigger Render if the secrets are present.


## Notes

- The current implementation uses local, lightweight components so it can run without paid API access.
- If you later want to connect Anthropic or a hosted embedding provider, add the relevant keys to `.env`.
- The system is designed for proposal generation and human review only.
- Project created by Bhukya Naresh.
