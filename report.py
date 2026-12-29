from datetime import date, timedelta

from reviews import load_reviews, weekly_report

reviews = load_reviews()
start = date.fromisoformat(min(r["date"] for r in reviews))
end = date.fromisoformat(max(r["date"] for r in reviews))

while start <= end:
    print(f"\nWeek of {start}")
    for item in weekly_report(reviews, start.isoformat()):
        print(f'  {item["theme"]} ({item["count"]}): {item["example"]}')
    start += timedelta(days=7)