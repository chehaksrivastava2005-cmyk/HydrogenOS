from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from twin.simulator import Simulator
import pandas as pd

from agents.digital_twin_agent import analyze_system
from agents.optimization_agent import optimize_system
from agents.experiment_agent import recommend_next_experiment
from agents.research_summarizer import summarize_research

sim = Simulator()

class SimulationInput(BaseModel):
    current: float
    voltage: float

class ResearchInput(BaseModel):
    question: str

app = FastAPI(title="HydrogenOS API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get("/")
def home():
    return {"message": "HydrogenOS Running"}

@app.get("/state")
def state():
    return analyze_system()

@app.get("/optimize")
def optimize():
    return optimize_system()

@app.get("/recommend")
def recommend():
    return {
        "recommended_current":
        recommend_next_experiment([0.8, 1.5, 2.2, 4.2])
    }

@app.post("/simulate")
def simulate(data: SimulationInput):

    state = sim.run(
        current=data.current,
        voltage=data.voltage
    )

    return {
        "current": state.current,
        "voltage": state.voltage,
        "power": state.power,
        "hydrogen": state.hydrogen_rate,
        "health": state.health_score,
        "efficiency": state.efficiency
    }

@app.get("/pareto")
def pareto():

    df = pd.read_csv("data/pareto_front.csv")

    return df.to_dict(orient="records")

@app.post("/research")
def research(data: ResearchInput):

    return summarize_research(
        data.question
    )
@app.get("/experimental-data")
def experimental_data():

    df = pd.read_csv(
        "data/experimental_data.csv"
    )

    return df.to_dict(
        orient="records"
    )

