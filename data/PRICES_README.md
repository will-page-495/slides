# data/prices.json — checked prices (source of truth for slides)
Key: "City|Country" exactly as in the calendar docs. Value:
{"hotel": "real hotel name", "hotel_pp": 189, "nights": 3, "flight_pp": 74,
 "airport": "Gatwick", "month": "March", "checked": "YYYY-MM-DD", "source": "where the prices came from"}
hotel_pp = hotel total for the stay divided by 2 (two adults sharing). flight_pp = cheapest sensible return per person.
run_week.py uses a row only if every field is filled and checked is within --max-price-age days (default 14).
Missing/stale rows: the slide keeps the old budget line marked "(est., flights extra)" and the pack shows a
"Not price-checked, do not post" warning for that video.
