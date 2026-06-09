# Topic 4: Manager–Worker Hierarchical Pipeline

## Objective

Demonstrate the hierarchical orchestration pattern in CrewAI.

## Agents

### Manager Agent
- Plans the workflow
- Delegates tasks
- Combines results

### Market Research Specialist
- Studies market trends
- Identifies customer needs

### Content Strategy Specialist
- Creates content ideas

### Social Media Specialist
- Creates social media campaigns

## Workflow

Manager
↓
Market Research Specialist
↓
Content Strategy Specialist
↓
Social Media Specialist
↓
Final Marketing Strategy

## Process Type

Hierarchical (Manager–Worker)

## Run

```bash
pip install -r requirements.txt
python manager_worker_pipeline.py
```