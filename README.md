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

## Inspect the two responses

Once the local server is running, request the two collections separately.

```bash
curl -sS http://127.0.0.1:5000/get-availeble-bets
curl -sS http://127.0.0.1:5000/get-match-odds
```

Check the JSON body even when the request succeeds. Both routes can return an `error` field when the parser cannot find `reactData`. If both fail together, inspect the shared extraction step before changing either route.

---

**Topics** · [python](https://github.com/topics/python) · [flask](https://github.com/topics/flask) · [rest-api](https://github.com/topics/rest-api) · [beautifulsoup](https://github.com/topics/beautifulsoup) · [sports-data](https://github.com/topics/sports-data)
