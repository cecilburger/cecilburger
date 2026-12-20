"""Live numbers for the receipt. Uses the gh CLI, so it needs GH_TOKEN or a gh login."""
import datetime as dt, json, os, subprocess
Q = "query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}"

def summary(days):
    "days: [(iso date, count)], oldest first, ending today"
    counts = [c for _, c in days]
    if not sum(counts): raise SystemExit("0 public contributions: is the Private contributions setting on? Receipt left as it was.")
    best = run = 0
    for c in counts:
        run = run + 1 if c else 0
        best = max(best, run)
    past = counts if counts[-1] else counts[:-1]      # a streak isn't broken until today is over
    now = next((i for i, c in enumerate(reversed(past)) if not c), len(past))
    plural = lambda n: f"{n} day" + ("" if n == 1 else "s")
    many = lambda n: f"{n:,} contribution" + ("" if n == 1 else "s")
    d = dt.date.fromisoformat(days[-1][0])
    return f"{d.day} {d:%b}", [("today", many(counts[-1]) if counts[-1] else "none yet"), ("last 7 days", many(sum(counts[-7:]))), ("streak", plural(now)), ("best streak", plural(best))]

def live():
    out = subprocess.run(["gh", "api", "graphql", "-f", "query=" + Q, "-f", "u=" + os.environ.get("PROFILE_USER", "cecilburger")], check=True, capture_output=True, text=True).stdout
    weeks = json.loads(out)["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    return summary([(d["date"], d["contributionCount"]) for w in weeks for d in w["contributionDays"]])
