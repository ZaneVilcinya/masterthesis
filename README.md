# Thesis dataset: generation and loading

## Files
- `recipe.yml` – Snowfakery recipe (accounts, contacts, cases, emails, knowledge articles, defects)
- `case_texts.csv`, `email_texts.csv`, `article_texts.csv` – LLM-generated texts read by the recipe
- `prepare_load.py` – turns the Snowfakery output into load-ready files
- `defect_list.py` – writes the list of defective records (ground truth)
- `add_article_status.py` – adds `ArticleStatus__c` (Current / Expired) to the knowledge article files
- `load_records.sh` – loads accounts, contacts, cases and emails (upsert on ThesisExternalID__c)
- `load_knowledge.sh` + `publish_knowledge.apex` – load and publishing of the articles
- `archive_knowledge.apex` + `delete_archived_knowledge.apex` – remove the published articles before a reload
- `restore.sh` – restore before every test run
- `evidence/` – Prompt Builder preview outputs used as the retrieval manipulation check

## Steps (run in Terminal inside this folder)
1. Generate the dataset ONCE and keep the output:
   `snowfakery recipe.yml --output-format csv --output-folder out`
2. Prepare the load files: `python3 prepare_load.py`
3. Write the defect list: `python3 defect_list.py`
4. Add the article status: `python3 add_article_status.py`
5. Load the records: `./load_records.sh`
6. Load and publish the articles (once): `./load_knowledge.sh`
7. Before every test run: `./restore.sh`, then refresh Data 360 manually
   (data streams; from C1 also the data transform and both identity resolution rulesets).

Do not run step 1 again: a new run produces different names, emails and case assignments.

## Reloading the knowledge articles
Knowledge__kav does not support external IDs, so articles cannot be upserted. To replace them:
1. `sf apex run --file archive_knowledge.apex --target-org thesis`
2. `sf apex run --file delete_archived_knowledge.apex --target-org thesis`
3. `./load_knowledge.sh`
4. In Data 360, refresh the Knowledge data stream (60 records) and rebuild the search index.

## Article status (change on 20 December 2026)
`ArticleStatus__c` (text) was added to Knowledge__kav: `Expired` for the six outdated versions
(KA-0019, KA-0021, KA-0023, KA-0025, KA-0042, KA-0052), `Current` for the other 54.

Reason: the C3 retriever first filtered on `ValidTo__c` (a date field). A filter on a date field
switched off vector search (`vectorSearchScore` 0, keyword search only), so C3 would have differed
from C0–C2 in the search method as well as in the filter. Tests with a text filter (equals and
not equal) kept hybrid search, so the filter was moved to a text status field. The articles were
reloaded and a new search index was created, because filter fields cannot be added to an existing index.

## Knowledge retrieval setup (Data 360)
Search index on Knowledge Article Version (Advanced Setup):
- Hybrid search, embedding model E5 Large V2
- Chunking: Passage Extraction, Strip HTML true, Max Tokens 512
- No ranking factors
- Filter fields include `ArticleStatus__c`

Retrievers (same index, identical except for the filter):

| Setting | C0–C2 retriever | C3 retriever |
|---|---|---|
| Number of results | 5 | 5 |
| Content | BodyContent__c | BodyContent__c |
| Title | Name | Name |
| Article_ID | ThesisExternalID__c | ThesisExternalID__c |
| Filter | none | ArticleStatus__c equals Current |

Prompt templates (Flex, one per retriever, identical except for the retriever):
- Input: Question (free text)
- Search text: `{!$Input:Question}`
- Text:

```
Answer the customer's question using the knowledge article content below.
If the content does not answer the question, say that you could not find the information.

Knowledge article content:
{!$EinsteinSearch:<retriever>.results}

Customer question:
{!$Input:Question}
```

Agents C0–C2 use the C0–C2 template; the C3 agent uses the C3 template.
