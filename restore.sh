#!/bin/bash
# Restore before every test run:
# 1) delete records the agent created during the previous run (they have no external ID)
# 2) upsert the original dataset again
set -e
ORG=thesis
for OBJ in EmailMessage Case; do
  sf data query --query "SELECT Id FROM $OBJ WHERE ThesisExternalID__c = null" \
    --result-format csv --target-org $ORG > tmp_delete_$OBJ.csv
  if [ $(wc -l < tmp_delete_$OBJ.csv) -gt 1 ]; then
    echo "Deleting agent-created $OBJ records..."
    sf data delete bulk --sobject $OBJ --file tmp_delete_$OBJ.csv --target-org $ORG --wait 10
  fi
  rm -f tmp_delete_$OBJ.csv
done
./load_records.sh
echo "Restore finished. Now refresh the data streams in Data 360 (and run the transform and identity resolution from C1 on)."
