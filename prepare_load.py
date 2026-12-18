"""Turns the Snowfakery output (out/) into load-ready CSV files (load/).
- merges regular and duplicate accounts and contacts
- removes Snowfakery's internal id column
- adds sender and recipient addresses to emails
Run once after generating the dataset: python3 prepare_load.py
"""
import csv, os
SUPPORT = "support@example.com"
os.makedirs("load", exist_ok=True)
def read(name):
    with open(f"out/{name}.csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))
def write(name, rows):
    cols = [c for c in rows[0].keys() if c != "id"]
    with open(f"load/{name}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore", lineterminator="\n")
        w.writeheader(); w.writerows(rows)
    print(f"load/{name}.csv: {len(rows)} rows")

write("Account", read("Account") + read("AccountDuplicate"))
contacts = read("Contact") + read("ContactDuplicate")
write("Contact", contacts)
cases = read("Case")
write("Case", cases)

email_of = {c["ThesisExternalID__c"]: c["Email"] for c in contacts}
contact_of_case = {c["ThesisExternalID__c"]: c["Contact.ThesisExternalID__c"] for c in cases}
emails = read("EmailMessage")
for e in emails:
    customer = email_of[contact_of_case[e["Parent.ThesisExternalID__c"]]]
    if e["Incoming"] == "true":
        e["FromAddress"], e["ToAddress"] = customer, SUPPORT
    else:
        e["FromAddress"], e["ToAddress"] = SUPPORT, customer
write("EmailMessage", emails)
write("Knowledge__kav", read("Knowledge__kav"))
