# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.

## Setup
```
pip install -r requirements.txt
pytest -q          # 3/3 pass
python app.py       # serves GET /jobs?city=Pune&q=analyst on :8000
```

See `NOTES.md` for what broke and what changed, and `ISSUE.md` for the original task.
