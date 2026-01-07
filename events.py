import csv
from functools import reduce, partial
from itertools import groupby
from collections import defaultdict

with open("events.csv", newline="", encoding="utf-8") as file:
    events = list(csv.DictReader(file))

events.sort(key=lambda e: e["user"])

total_events = reduce(lambda acc, _: acc + 1, events, 0)
print("Total events:", total_events)

def count_field(acc, row, *, field):
    acc[row[field]] += 1
    return acc

count_actions = partial(count_field, field="action")

action_summary = reduce(
    count_actions,
    events,
    defaultdict(int)
)

print("Actions summary:", dict(action_summary))

user_events = {
    user: list(group)
    for user, group in groupby(events, key=lambda e: e["user"])
}

users_sorted = sorted(
    user_events.items(),
    key=lambda x: len(x[1]),
    reverse=True
)

top_user, rows = users_sorted[0]
print(f"Top user: {top_user} events: {len(rows)}")

print("\nAll users sorted by event count:")

for user, rows in users_sorted:
    print(user, "events:", len(rows))

def session_aggregate(acc, row):
    if row["action"] == "login":
        acc["login"] += 1
    elif row["action"] == "logout":
        acc["logout"] += 1
    return acc

total_completed = 0
total_incomplete = 0

for user, rows in user_events.items():
    counters = reduce(
        session_aggregate,
        rows,
        {"login": 0, "logout": 0}
    )

    completed = min(counters["login"], counters["logout"])
    incomplete = abs(counters["login"] - counters["logout"])

    total_completed += completed
    total_incomplete += incomplete

    print(
        user,
        "completed sessions =", completed,
        "incomplete sessions =", incomplete
    )

print("\nTotal completed sessions:", total_completed)
print("Total incomplete sessions:", total_incomplete)