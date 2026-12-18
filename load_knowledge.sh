#!/bin/bash
# One-time load of the 60 knowledge articles (inserted as drafts), followed by publishing.
set -e
ORG=thesis
sf data import bulk --sobject Knowledge__kav --file load/Knowledge__kav.csv --line-ending LF --target-org $ORG --wait 10
sf apex run --file publish_knowledge.apex --target-org $ORG
