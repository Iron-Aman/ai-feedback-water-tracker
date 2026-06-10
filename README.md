# AI Feedback Water Tracker

A Streamlit-based water tracking application with AI-powered hydration feedback.

## Features

- Track daily water intake
- Store hydration history
- AI-generated hydration feedback
- FastAPI backend
- Streamlit dashboard

## Project Structure

```text
.
├── dashboard.py
├── requirements.txt
├── src/
│   ├── agent.py
│   ├── api.py
│   ├── database.py
│   └── logger.py
└── README.md
```

## Installation

```bash
pip install -r requirements.txt
```

## Run Dashboard

```bash
streamlit run dashboard.py
```

## Run API

```bash
python -m uvicorn src.api:app --reload
```

## Author

Aman Verma