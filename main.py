from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# -------------------------------
# In-memory storage
# -------------------------------
agents = {}
usage_logs = {}
processed_requests = set()

# -------------------------------
# Models
# -------------------------------
class Agent(BaseModel):
    name: str
    description: str
    endpoint: str

class Usage(BaseModel):
    caller: str
    target: str
    units: int
    request_id: str

# -------------------------------
# PART 1: AGENT REGISTRY
# -------------------------------

# Add Agent
@app.post("/agents")
def add_agent(agent: Agent):
    if agent.name in agents:
        raise HTTPException(status_code=400, detail="Agent already exists")

    agents[agent.name] = agent
    return {"message": "Agent added successfully"}

# List Agents
@app.get("/agents")
def list_agents():
    return list(agents.values())

# Search Agents
@app.get("/search")
def search_agents(q: str):
    q = q.lower()
    results = []

    for agent in agents.values():
        if q in agent.name.lower() or q in agent.description.lower():
            results.append(agent)

    return results

# -------------------------------
# PART 2: USAGE LOGGING
# -------------------------------

@app.post("/usage")
def log_usage(data: Usage):

    # validation
    if not all([data.caller, data.target, data.units, data.request_id]):
        raise HTTPException(status_code=400, detail="Missing fields")

    # check if agents exist
    if data.caller not in agents or data.target not in agents:
        raise HTTPException(status_code=400, detail="Unknown agent")

    # idempotency check
    if data.request_id in processed_requests:
        return {"message": "Duplicate request ignored"}

    processed_requests.add(data.request_id)

    # log usage
    if data.target not in usage_logs:
        usage_logs[data.target] = 0

    usage_logs[data.target] += data.units

    return {"message": "Usage logged successfully"}

# -------------------------------
# PART 3: USAGE SUMMARY
# -------------------------------

@app.get("/usage-summary")
def usage_summary():
    return usage_logs

# -------------------------------
# OPTIONAL HOME ROUTE
# -------------------------------

@app.get("/")
def home():
    return {"message": "API is running 🚀"}
