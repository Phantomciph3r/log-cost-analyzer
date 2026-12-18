import csv
import json
def count_levels(entries):
    counts = {}
    for entry in entries:
        level = entry["level"]
        if level in ["ERROR", "WARNING"]:
            service = entry["service"]
            if service not in counts:
                counts[service] = {"ERROR": 0, "WARNING": 0}
            counts[service][level] += 1
    return counts
def total_teams(rows):
    totals = {}
    for row in rows:
        team = row["team"]
        if team not in totals:
            totals[team] = {"cost": 0, "budget": 0}
        totals[team]["cost"] += float(row["cost"])
        totals[team]["budget"] += float(row["budget"])
    for team in totals:
                totals[team]["over"] = totals[team]["cost"] > totals[team]["budget"]
    return totals
def save_json(services, teams, skipped):
     data = {"services": services, "teams": teams, "skipped": skipped}
     with open("report.json", "w") as f:
          json.dump(data, f, indent=2)


def save_csv(teams):
    with open("report.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["team", "total_cost", "total_budger", "over_budget"])
            for team, info in teams.items():
                writer.writerow([team, info["cost"], info["budget"], info["over"]])