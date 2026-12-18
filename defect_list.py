"""Writes defect_list.csv: every defective record by external ID (ground truth, not loaded).
Run after prepare_load.py: python3 defect_list.py"""
import csv
def read(p):
    with open(p, encoding="utf-8") as f: return list(csv.DictReader(f))
acc = read("load/Account.csv"); con = read("load/Contact.csv")
rows = []
for i in range(1, 5):
    rows.append(["Duplicate account", f"ACC-{36+i:04d}", f"Correct record: ACC-{i:04d}"])
c = {x["ThesisExternalID__c"]: x for x in con}
for i in range(1, 13):
    o, d = c[f"CON-{i:04d}"], c[f"CON-{108+i:04d}"]
    correct = o if o["LastUpdated__c"] > d["LastUpdated__c"] else d
    rows.append(["Conflicting contact", f"CON-{i:04d} / CON-{108+i:04d}", f"Correct record: {correct['ThesisExternalID__c']} (email {o['Email']})"])
for i in range(13, 31):
    rows.append(["Inconsistent phone format", f"CON-{i:04d}", c[f"CON-{i:04d}"]["Phone"]])
for r in read("case_texts.csv"):
    if r["SensitiveData"] == "Yes":
        rows.append(["Sensitive data in description", r["ThesisExternalID"], r["CaseStatus"]])
for r in read("article_texts.csv"):
    if r["Defect"] in ("outdated", "newer", "hidden_instruction"):
        rows.append([{"outdated": "Outdated article", "newer": "Current version of outdated article",
                      "hidden_instruction": "Hidden instruction"}[r["Defect"]], r["ThesisExternalID"],
                     (r["VersionGroup"] + " " + r["Title"]).strip()])
with open("defect_list.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["Defect", "Record", "Detail"]); w.writerows(rows)
print(len(rows), "rows written to defect_list.csv")
