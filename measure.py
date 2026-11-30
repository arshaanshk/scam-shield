import csv
from backend.rules import check

rows = list(csv.DictReader(open("examples.csv", encoding="utf-8")))
correct = missed = false_alarms = 0
for row in rows:
    got = check(row["text"])["verdict"]
    want = row["expected"]
    if got == want:
        correct += 1
    elif want in ("scam", "suspicious") and got == "unsure":
        missed += 1
        print("MISSED:", row["text"])
    elif want == "unsure" and got != "unsure":
        false_alarms += 1
        print("FALSE ALARM:", row["text"])
    else:
        print("DIFFERENT:", row["text"], "| wanted", want, "| got", got)

print(len(rows), "examples,", correct, "correct,", missed, "missed scams,", false_alarms, "false alarms")