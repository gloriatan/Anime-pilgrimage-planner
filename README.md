# Anime Pilgrimage Planner

Pick a city in Japan, a travel style and the anime you love, and get a day-by-day pilgrimage plan with a cost breakdown.

选城市、旅行风格和动漫作品，生成按天安排的圣地巡礼路线和预算。内置 44 部作品、65 个地点、7 座城市。

## Run

```bash
pip install -r requirements.txt
python flask_backend.py
```

Open http://localhost:8001. Styling and charts load from public CDNs, so the page needs an internet connection.

## How it plans

1. **Filter by style.** Budget keeps free spots only. Luxury prefers paid spots and falls back to all of them if there are none. Balanced keeps everything.
2. **Group by area.** Spots in the same area go on the same day, with at most five per day.
3. **Estimate the cost.** Single fares are compared with the city's day-pass price and the cheaper one is used. Entry fees, food and accommodation are added on top. The last night is not charged on multi-day trips.

## Limits

- Routes are grouped by area name, not by real distance or opening hours.
- Fares, food and accommodation are reference estimates, not live prices.

## Code

| File | Purpose |
|---|---|
| `flask_backend.py` | API and page serving |
| `planning_algorithms_structured.py` | Filtering, grouping and cost estimation |
| `data_manager_class.py` | Queries over the JSON data |
| `anime_pilgrimages.json` | Works and locations |
| `Anime.html` | Web page |
| `test_planner.py` | Tests: `python -m unittest` |

Python · Flask · JavaScript · Chart.js
