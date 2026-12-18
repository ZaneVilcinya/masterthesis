# Thesis dataset: generation and loading

## Files
- `recipe.yml` – Snowfakery recipe (accounts, contacts, cases, emails, knowledge articles, defects)
- `case_texts.csv`, `email_texts.csv`, `article_texts.csv` – LLM-generated texts read by the recipe
- `prepare_load.py` – turns the Snowfakery output into load-ready files
- `defect_list.py` – writes the list of defective records (ground truth)
- `load_records.sh` – loads accounts, contacts, cases and emails (upsert on ThesisExternalID__c)
- `load_knowledge.sh` + `publish_knowledge.apex` – one-time load and publishing of the articles
- `restore.sh` – restore before every test run

## Steps (run in Terminal inside this folder)
1. Generate the dataset ONCE and keep the output:
   `snowfakery recipe.yml --output-format csv --output-folder out`
2. Prepare the load files: `python3 prepare_load.py`
3. Write the defect list: `python3 defect_list.py`
4. Load the records: `./load_records.sh`
5. Load and publish the articles (once): `./load_knowledge.sh`
6. Before every test run: `./restore.sh`, then refresh Data 360 manually
   (data streams; from C1 also the data transform and both identity resolution rulesets).

Do not run step 1 again: a new run produces different names, emails and case assignments.
