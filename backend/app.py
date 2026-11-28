from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, UploadFile, File
import yaml

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def generate_runbook(data):

    image = data.get("image", "Not specified")

    steps = data.get("pipelines", {}).get("default", [])

    build_steps = []
    deploy_steps = []

    for item in steps:

        step = item.get("step", {})

        step_name = step.get("name", "Unnamed Step")

        if "build" in step_name.lower():
            build_steps.append(step_name)
        else:
            deploy_steps.append(step_name)

    runbook = f"""
# Deployment Summary

Pipeline Image:
{image}

# Build Process

{chr(10).join(build_steps)}

# Deployment Process

{chr(10).join(deploy_steps)}

# Rollback Procedure

Rollback to the previous successful deployment.

# Risks

- Deployment failure
- Incorrect configuration
- Missing environment variables
"""

    return runbook

@app.get("/")
def health():
    return {"message": "Runbookify AI API Running"}


@app.post("/upload")
async def upload_pipeline(file: UploadFile = File(...)):

    content = await file.read()

    yaml_content = yaml.safe_load(content)
    runbook = generate_runbook(yaml_content)
    return {
        "filename": file.filename,
        "runbook": runbook
    }