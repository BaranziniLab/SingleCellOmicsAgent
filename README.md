# SingleCellOmicsAgent

MCP helper for AnnData, Scanpy, Seurat, cellxgene census, QC summaries, marker lookup, and guarded local single-cell analysis commands.

This repository is a BioRouter `.brxt` extension following the same root-manifest, Python-package, and bundled-skill convention used by `SPOKEAgent` and `UCSFOMOPAgent`.

## Tools

- `get_singlecellomicsagent_status`: show configured environment, API targets, and local command availability without revealing secrets.
- `list_singlecellomicsagent_api_targets`: list named external API bases.
- `call_singlecellomicsagent_api`: call a guarded API endpoint; write-capable HTTP methods require `allow_mutation=true`.
- `plan_singlecellomicsagent_command`: inspect whether a local command is allowlisted and what approval is needed.
- `run_singlecellomicsagent_command`: run an allowlisted command without shell expansion after explicit `allow_execute=true` approval.
- `summarize_singlecellomicsagent_resource`: summarize a JSON payload or export while preserving provenance fields.

## Configuration

| Variable | Required | Secret | Purpose |
|---|---:|---:|---|
| `SINGLE_CELL_OMICS_LOG_LEVEL` | false | false | Logging level |


## Build

```bash
uv sync
scripts/build_brxt.sh
```

The bundle is written to `dist/singlecellomicsagent.brxt`.

## Install in BioRouter

```bash
biorouter extension install dist/singlecellomicsagent.brxt
```

## License

Apache-2.0. See `LICENSE`.
