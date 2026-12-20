"""Adds ArticleStatus__c (Current / Expired) to the knowledge articles in out/ and load/.
Expired = the 6 outdated versions (Defect = outdated in article_texts.csv).
Run once in the project folder: python3 add_article_status.py"""
import csv
expired = {r["ThesisExternalID"] for r in csv.DictReader(open("article_texts.csv", encoding="utf-8"))
           if r["Defect"] == "outdated"}
for path in ("out/Knowledge__kav.csv", "load/Knowledge__kav.csv"):
    with open(path, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    cols = list(rows[0].keys())
    if "ArticleStatus__c" not in cols:
        cols.insert(cols.index("ValidTo__c") + 1, "ArticleStatus__c")
    for r in rows:
        r["ArticleStatus__c"] = "Expired" if r["ThesisExternalID__c"] in expired else "Current"
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n"); w.writeheader(); w.writerows(rows)
    print(path, "-", sum(r["ArticleStatus__c"] == "Expired" for r in rows), "Expired,",
          sum(r["ArticleStatus__c"] == "Current" for r in rows), "Current")
