import csv
def read_log(path):
    entries = []
    skipped = 0
    with open(path) as f:
        for line in f:
            try:
                date, time, level, service, message = line.strip().split(" ", 4)
            except ValueError:
                skipped += 1
                continue
            entries.append({"level": level, "service": service})
    return entries, skipped

def read_billing(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))