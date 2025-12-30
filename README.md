🔍 X-Ray — Decision Debugging for Multi-Step Systems

X-Ray is a lightweight decision-level observability system for debugging multi-step, non-deterministic pipelines such as LLM workflows, ranking systems, and rule-based filters.

Traditional logging and tracing answer “what happened?”
X-Ray answers “why did the system make this decision?”

🚩 Problem

Modern software pipelines often involve:

Non-deterministic steps (LLMs, heuristics)

Large candidate sets (search APIs, databases)

Business rules and filters

Ranking and final selection

When the final output is wrong, traditional logs make it hard to determine:

Which step caused the issue

Which candidates were eliminated

Why a particular option was selected

X-Ray provides end-to-end transparency into decision reasoning at each step.

✅ What This Project Includes
1️⃣ X-Ray SDK (Core)

A general-purpose Python SDK that captures, for each step:

Inputs

Outputs

Human-readable reasoning

Structured metadata (e.g., candidate evaluations)

2️⃣ Demo Pipeline

A mock competitor product selection workflow:

Keyword generation (simulated LLM)

Candidate search (mock data)

Filtering (price, rating, review count)

Ranking and final selection

3️⃣ Dashboard UI

A minimal React dashboard to:

Run the pipeline

Visualize execution steps

Inspect why decisions were made

🧠 How X-Ray Is Different from Tracing
Aspect	Traditional Tracing	X-Ray
Focus	Performance & flow	Decision reasoning
Granularity	Function / service	Business logic
Data	Spans, timings	Inputs, filters, evaluations
Question answered	“What happened?”	“Why this output?”
🏗️ Architecture
demo_app/
├── xray/                 # X-Ray SDK
│   ├── models.py
│   ├── recorder.py
│   └── context.py
│
├── demo_pipeline/        # Demo workflow
│   └── pipeline.py
│
├── api/                  # FastAPI backend
│   └── main.py
│
└── frontend/dashboard/   # React UI

🔧 X-Ray SDK Design
Core abstraction: step()
xray.step(
    name="apply_filters",
    input={...},
    output={...},
    reasoning="Filtered by price, rating, and review thresholds",
    metadata={...}
)

Design principles

Single, explicit primitive (step)

Flexible schema (domain-agnostic)

Human-readable reasoning

Optimized for debugging, not metrics

🚀 How to Run
Backend (FastAPI)
cd demo_app
pip install -r requirements.txt
uvicorn api.main:app --reload


Backend:

http://127.0.0.1:8000


Swagger UI:

http://127.0.0.1:8000/docs

Frontend (React + Vite)
cd demo_app/frontend/dashboard
npm install
npm run dev


Frontend:

http://localhost:5173

🧪 Using the Demo

Open the dashboard

Click Run Demo Pipeline

View the execution steps on the left

Select a step to inspect:

Inputs

Outputs

Reasoning

Candidate-level metadata

This makes it easy to identify where and why a decision went wrong.

🧠 Design Decisions

Decision-level visibility instead of low-level tracing

Explicit reasoning strings at every step

Minimal UI focused on debuggability

In-memory storage to keep scope tight

⚠️ Known Limitations

In-memory execution storage

Simulated (mock) LLM behavior

No execution comparison view

No persistence or authentication

🔮 Future Improvements

Side-by-side execution comparison

Querying/filtering failed candidates

Persistent storage (SQLite / Postgres)

Streaming X-Ray events

Capturing LLM prompts and responses

🎯 Summary

X-Ray turns opaque, multi-step pipelines into explainable systems.
Instead of guessing why a system behaved a certain way, developers can see exactly how and why decisions were made.

Author

Built as part of a Founding Full-Stack Engineer take-home assignment, with a focus on system design, clarity, and debuggability.