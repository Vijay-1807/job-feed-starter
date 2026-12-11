# Notes

**Broke:** 3 bugs, matching ISSUE.md: (1) `normalize_city` looked up the alias dict with the
raw-cased string, so "Bangalore"/"bangalore" never matched the lowercase keys. (2) `min_years`
took `nums[-1]` (last number), so "0-2 yrs" returned 2 instead of the lowest bound 0 — freshers
were being filtered out. (3) `dedupe` keyed on raw `company`/`title`/`city`, so same post with
different casing counted twice.

**Changed:** lowercase before the alias lookup; take `nums[0]` instead of `nums[-1]`; lowercase
+ strip the dedupe key fields. Added `search(jobs, city, role_contains, fresher_only=True)` to
`jobfeed/feed.py` (cleans, then filters, then sorts newest-first by `posted_on`) and a tiny
Flask app (`app.py`) serving `GET /jobs?city=&q=&fresher_only=`.

**Threw away / limits:** picked the backend track only (not frontend). Didn't add pagination,
auth, or a persistent DB — JSON is loaded once at startup, fine for 325 fixed records but not
real traffic. Didn't deploy to a public host (no hosting account in this environment) — ran and
curl-tested it locally instead; happy to deploy live on the call if needed.
