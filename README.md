# HydrogenOS

HydrogenOS is an experimental hydrogen electrolyzer research platform built around a digital twin, agent orchestration, and a browser-based dashboard. It integrates physics-driven simulation, health scoring, optimization, experiment planning, and research summarization into a lightweight FastAPI backend and frontend UI.

## What this project does

- Simulates hydrogen electrolyzer behavior using current, voltage, temperature, and pressure inputs.
- Computes hydrogen production, efficiency, power, internal resistance, health score, and degradation.
- Executes an optimization workflow to find an operating current that maximizes performance.
- Recommends new experimental operating points based on the largest unexplored gap in tested currents.
- Summarizes hydrogen research documents using a TF-IDF similarity model and keyword extraction.
- Serves both analytics and experimental datasets through REST API endpoints.
- Provides a dashboard UI for system status, plotting, and planner queries.

## Architecture overview

### Core packages

- `twin/`
  - `simulator.py` — main Electrolyzer state simulator.
  - `physics.py` — physical model functions (power, hydrogen production, volume).
  - `health.py` — internal resistance and degradation/health scoring.
  - `state.py` — model state container.
  - `polarization.py` — voltage model for synthetic experiment generation.
  - `experimental_model.py` — utilities for experimental data interpolation.

- `agents/`
  - `digital_twin_agent.py` — returns current system state from the simulator.
  - `optimization_agent.py` — loads an Optuna study and reports optimal operating conditions.
  - `experiment_agent.py` — proposes the next experiment current using largest-gap sampling.
  - `knowledge_agent.py` — provides domain explanation text for planner outputs.
  - `research_summarizer.py` — extracts concise summaries from research documents.
  - `planner_agent.py` — runs a planner-style summary combining system state, knowledge, and experiment recommendation.
  - `orchestrator.py` — routes natural queries to the appropriate agent domain.

- `optimization/`
  - `optimizer.py` — Optuna study to maximize a custom objective for current selection.
  - `pareto_optimizer.py` — generates a Pareto frontier for hydrogen, health, and power trade-offs.

- `api/`
  - `server.py` — FastAPI application exposing system and dataset endpoints.

- `dashboard/`
  - `index.html` and `pages/` — frontend navigation pages.
  - `app.js` — browser-side logic for data fetching, planner prompts, and chart rendering.

- `data/`
  - `synthetic_experiments.csv` — generated experiment dataset.
  - `pareto_front.csv` — Pareto frontier output.
  - `experimental_data.csv` — experimental lookup data used by the `experimental_model`.

## Detailed features

- **Digital twin modeling**
  - Simulates electrolyzer state using `twin.simulator.Simulator.run()`.
  - Returns power, hydrogen production, efficiency, health score, and internal resistance.

- **Optimization**
  - Uses Optuna to search for a current value that maximizes the objective function.
  - The optimization agent computes a corresponding operating voltage using a linear model.

- **Experiment recommendation**
  - Finds the largest gap in a sorted list of tested current values.
  - Recommends the midpoint of that gap as the next experiment.

- **Research summarization**
  - Uses TF-IDF and cosine similarity over a paper knowledge base.
  - Extracts keyword-rich sentences from the closest matching research document.

- **Planner & orchestrator**
  - `planner_agent` combines system state, knowledge explanation, and experiment recommendation.
  - `orchestrator` maps user queries to domains like health, optimization, or experiments.

- **Dashboard integration**
  - Frontend pages call the API for live system metrics.
  - The planner page accepts natural queries for optimization, health, and experiment suggestions.
  - Visual charts display Pareto, health, and production trends.

## API Endpoints

The backend defaults to `http://127.0.0.1:8000` when run locally.

- `GET /` — service health check
- `GET /state` — return current digital twin analysis
- `GET /optimize` — return optimization agent output
- `GET /recommend` — return the next experiment current recommendation
- `POST /simulate` — simulate a custom current/voltage input
- `GET /pareto` — return Pareto front records from `data/pareto_front.csv`
- `POST /research` — summarize research for a given question
- `GET /experimental-data` — return records from `data/experimental_data.csv`

### Example `POST /simulate`

```json
{
  "current": 2.21,
  "voltage": 2.45
}
```

### Example `POST /research`

```json
{
  "question": "How does temperature affect hydrogen efficiency?"
}
```

## Running the project

### Install dependencies

The repository currently does not include a populated `requirements.txt`. Based on code usage, install:

```bash
pip install fastapi uvicorn pydantic pandas numpy optuna scikit-learn
```

If you use the research summarizer or any knowledge-base features, ensure `scikit-learn` is installed.

### Start the API server

From the repository root:

```bash
uvicorn api.server:app --reload
```

### Generate datasets and results

- Synthetic experiment dataset:

```bash
python simulation_engine.py
```

- Pareto frontier dataset:

```bash
python optimization/pareto_optimizer.py
```

- Optuna optimization study:

```bash
python optimization/optimizer.py
```

### Run example outputs

- `python main.py` — prints a single digital twin state summary.
- `python agents/planner_agent.py` — prints planner outputs combining state, knowledge, and recommendation.

## Dashboard usage

Open `dashboard/index.html` or `dashboard/pages/dashboard.html` in a browser. The UI expects the backend at `http://127.0.0.1:8000`.

Key dashboard pages:

- `dashboard/pages/dashboard.html` — overview of system metrics, recommendations, and charts
- `dashboard/pages/digital_twin.html` — digital twin controls and state view
- `dashboard/pages/optimization.html` — optimizer output and analysis
- `dashboard/pages/experiments.html` — experiment agent status
- `dashboard/pages/knowledge_graph.html` — knowledge and research visualization
- `dashboard/pages/planner.html` — ask HydrogenOS about optimization, health, or experiment planning

## Data notes

- `data/synthetic_experiments.csv` is produced by `simulation_engine.py`.
- `data/pareto_front.csv` is produced by `optimization/pareto_optimizer.py`.
- `data/experimental_data.csv` is used by `twin/experimental_model.py` for interpolation.
- The `/experimental-data` endpoint returns this dataset as JSON.

## Development notes

- `requirements.txt` is empty in the current repository state; populate it when dependencies are finalized.
- The dashboard JavaScript fetches the API at `127.0.0.1:8000`; update the URL if hosting elsewhere.
- The research summarizer depends on a `knowledge_base/processed/papers.csv` dataset and TF-IDF vectorization.

## Disclaimer

This repository is intended for experimentation and research prototyping, not for production deployment. Use it as a base for hydrogen electrolyzer simulation workflows, agent-driven optimization, and interactive planning.
