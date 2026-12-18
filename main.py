import sys
from tabulate import tabulate
from report import count_levels, total_teams
from parsers import read_log, read_billing 

try:
    entries, skipped = read_log(sys.argv[1])
    rows = read_billing(sys.argv[2])
except FileNotFoundError as error:
    print (f"File not found: {error.filename}")
    sys.exit(1)
table = []
for service, counts in count_levels(entries).items():
    table.append([service, counts["ERROR"], counts["WARNING"]])
print(tabulate(table, headers=["Service", "ERROR", "WARNING"]))
team_table = []
for team, info in total_teams(rows).items():
    over = "Yes" if info["over"] else "No"
    team_table.append([team, info["cost"], info["budget"], over])
print(tabulate(team_table, headers=["Team", "Total cost", "Total budget", "Over budget?"], floatfmt=".2f"))
print(f"Malformed log lines skipped: {skipped}")
from report import save_json, save_csv

save_json(count_levels(entries), total_teams(rows), skipped)
save_csv(total_teams(rows))