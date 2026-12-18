#!/bin/bash
# Loads (or restores) accounts, contacts, cases and emails with an upsert on the external ID.
# Running it again returns these records to their original values.
set -e
ORG=thesis
for OBJ in Account Contact Case EmailMessage; do
  echo "Upserting $OBJ..."
  sf data upsert bulk --sobject $OBJ --file load/$OBJ.csv --external-id ThesisExternalID__c \
    --line-ending LF --target-org $ORG --wait 10
done
