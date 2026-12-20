# Marathonbet Event API

A Flask service that reads event and market data embedded in a web page and exposes the two collections as JSON.

## Routes

| Request | Response |
| --- | --- |
| `GET /get-availeble-bets` | The `events` collection |
| `GET /get-match-odds` | The `markets` collection |

The spelling `availeble` matches the route registered in [app.py](app.py). Both endpoints use the same extraction function.

## Local development

Set up a Python environment with Flask, Requests, Beautiful Soup, and PyYAML. Inspect the source settings in [scraper.py](scraper.py) before making live requests. From this directory run `python -m flask --app app run`.

[driver.py](driver.py) handles HTTP and HTML parsing. The scraper searches script tags for a `reactData` assignment. If the response contains `{"error":"reactData not found"}`, check whether the HTML still contains that assignment. [file.html](file.html) provides a local snapshot for inspecting the expected structure.
