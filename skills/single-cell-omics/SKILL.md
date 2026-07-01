---
name: single-cell-omics
description: Use SingleCellOmicsAgent when working with single-cell omics tooling data, APIs, local tools, provenance, or reproducibility checks from inside BioRouter.
license: Apache-2.0
user-invocable: false
---

# SingleCellOmicsAgent Skill

Use this extension to inspect single-cell datasets, plan QC/differential workflows, query atlas metadata, and run local analysis commands only after explicit approval.

## Operating rules

- Start with `get_singlecellomicsagent_status` to confirm configured API targets, optional credentials, and command availability.
- Use `list_singlecellomicsagent_api_targets` before constructing API paths.
- Prefer read-only `GET` API calls while exploring.
- Do not use mutation-capable API methods unless the user explicitly approves the exact platform, resource, and expected side effect.
- Use `plan_singlecellomicsagent_command` before local or remote execution.
- Do not run `run_singlecellomicsagent_command` unless the user has approved the exact command, arguments, working directory, and side effects.
- Preserve accession IDs, DOIs, PMIDs, PMCID, versions, timestamps, file paths, command lines, and URLs in final reports.
- Never print API tokens, passwords, bearer headers, cookies, SSH keys, or session secrets.
