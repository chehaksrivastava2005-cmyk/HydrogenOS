from agents.digital_twin_agent import *
from agents.experiment_agent import *

class Orchestrator:

    def route(self, query):

        query = query.lower()

        if "health" in query:
            return "digital_twin"

        if "hydrogen" in query:
            return "digital_twin"

        if "optimize" in query:
            return "optimizer"

        if "experiment" in query:
            return "experiment"

        return "unknown"