# HydrogenOS

HydrogenOS is a research-oriented hydrogen electrolyzer platform combining a digital twin, optimization agents, experiment recommendation, and a lightweight FastAPI backend. The repository includes a simulation engine, agent modules, a Pareto optimization workflow, and a browser-based dashboard.

## Key Concepts

- **Digital Twin**: The `twin` package defines an electrolyzer simulator with physical and health models.
- **Agents**: The `agents` package contains modular logic for system analysis, optimization, experiment recommendation, and planning.
- **API**: The `api/server.py` file exposes a FastAPI service for state queries, optimization, experiment recommendations, simulation, and Pareto data.
- **Dashboard**: The `dashboard` folder contains JavaScript-driven UI pages that call the backend and visualize agent outputs.
- **Data**: The `data` folder stores generated experiment datasets and Pareto front results.

## Repository Structure

- `main.py` — example digital twin run and printout.
- `simulation_engine.py` — generates synthetic experiment data using the simulator.
- `api/server.py` — FastAPI application with endpoints for system state, optimization, recommendation, simulation, and Pareto data.
- `agents/` — digital twin, experiment, optimization, planner, and orchestrator logic.
- `twin/` — simulator, physics, health, state, and polarization models.
- `optimization/` — optimization and Pareto front workflows.
- `dashboard/` — frontend code and HTML pages.
- `data/` — generated CSV files such as `synthetic_experiments.csv` and `pareto_front.csv`.

## Features

- Simulate electrolyzer behavior for current, voltage, temperature, and pressure.
- Analyze system performance via a digital twin agent.
- Optimize operating current using an Optuna-based study.
- Recommend the next experimental current value by identifying the largest gap between tested points.
- Serve results through a REST API for frontend integration.
- Generate synthetic experiment data and Pareto frontier CSV outputs.

## Running the Project

### 1. Install dependencies

Dependencies are inferred from the code and may include:

```bash
pip install fastapi uvicorn pydantic pandas numpy optuna
```

### 2. Run the API server

Start the FastAPI backend from the repository root:

```bash
uvicorn api.server:app --reload
```

The server provides endpoints such as:

- `GET /` — health check
- `GET /state` — digital twin state analysis
- `GET /optimize` — best optimization result
- `GET /recommend` — next experiment recommendation
- `POST /simulate` — run a simulation for specific current/voltage inputs
- `GET /pareto` — return Pareto front data from `data/pareto_front.csv`

### 3. Generate data

Produce synthetic experiment records:

```bash
python simulation_engine.py
```

Generate Pareto frontier data:

```bash
python optimization/pareto_optimizer.py
```

Run the optimization study:

```bash
python optimization/optimizer.py
```

### 4. Use the dashboard

Open `dashboard/index.html` in a browser or serve the `dashboard` folder from a local web server. The dashboard pages fetch backend data from `http://127.0.0.1:8000` by default.

## Notes

- `requirements.txt` is present but currently empty. Use the dependency list above or inspect the code for runtime requirements.
- The API relies on `data/pareto_front.csv` for the `/pareto` endpoint.
- The repository is designed as an experimental hydrogen system research platform rather than a production product.

## Contact

Refer to this repository for exploring hydrogen electrolyzer simulation, optimization, and lightweight agent-driven analytics.