from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"project": "python-api-gateway is running"}

# Simple gateway example
@app.get("/gateway")
def gateway_route():
    return {"message": "API Gateway route"}
