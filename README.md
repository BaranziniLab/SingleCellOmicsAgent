# Single Cell Omics

A Biorouter extension for CZ CELLxGENE Discover.

Final release. CZ CELLxGENE Discover lookups, now part of CellxGene Census, which replaces this extension. It keeps working until you switch, and gets no further updates. The local command runner is removed.

Current version: **0.2.0**

> **Sunset.** Single Cell Omics is now part of CellxGene Census (BAAM id cellxgenecensusagent). This extension gets no further updates. Why: Its cellxgene lookups are now part of CellxGene Census. The local Python, Rscript and uv command runner is removed: use the Developer shell. Use instead: Install CellxGene Census from BAAM. Run local Scanpy or Seurat code with the Developer extension.

This is a Biorouter extension (a `.brxt` bundle) built on the BRXT adapter kit
1.0.0. Install it from BAAM in Biorouter, or from a file:

```bash
biorouter extension install dist/singlecellomicsagent.brxt
```

## Tools

- `singlecell_status`: shows which targets are configured, their routes and which settings are present. It never shows a value and makes no network call.
- `singlecell_get`: reads from a target. It sends `GET`, or `POST` on routes declared as reads, and is marked read only, so Biorouter's Smart approval runs it without asking.

## Targets

| Target | Base URL | Credential | Reads | Writes |
| --- | --- | --- | --- | --- |
| `cellxgene_census` | `https://api.cellxgene.cziscience.com` | none | GET `/**` | none |
| `cellxgene_discover` | `https://api.cellxgene.cziscience.com/discover/v1` | none | GET `/**` | none |

## Settings

| Variable | Required | Secret | Purpose |
| --- | --- | --- | --- |
| `SINGLE_CELL_OMICS_LOG_LEVEL` | no | no | Logging level |

## How it protects your credentials

- Each credential is attached only to requests for its own target's host. A full URL
  that names another host, a path starting with `//`, plain `http` and a redirect to
  another host are all refused, so a prompt that names a URL cannot move a key off
  the service it belongs to.
- Reads use `GET`, or `POST` on the routes declared as reads. Writes go through a
  separate tool that Biorouter asks you to approve every time, and only to declared
  routes.
- The extension never runs a local command. Use Biorouter's Developer shell for that.
- Credential values never appear in tool results, error messages or logs.

## Develop and release

```bash
uv sync
uv run python -m unittest discover -s tests -v   # contract tests and leak suite
uv run python scripts/build_brxt.py               # writes dist/singlecellomicsagent.brxt and SHA256SUMS
uv run python scripts/version.py X.Y.Z            # moves every version string together
```

Push a tag `vX.Y.Z` equal to the manifest version to publish a release. The release
workflow refuses any other tag. Do not edit `src/singlecellomicsagent/_kit/` or `tests/kit_testing/`:
they are vendored from the kit in the Biorouter repository
(`scripts/brxt-adapter-kit/`, documented in `docs/extensions/brxt-adapter-kit.md`).

## Provenance and credits

Made by the Baranzini Lab (Wanjun Gu, UCSF).

Original work of the Baranzini Lab.

Its content now lives in cellxgenecensus.

Version 0.2.0 was the final release under the historical ID `singlecellomicsagent`. The catalog lists the successor as CELLxGENE Census.

The extension and the Biorouter BRXT adapter kit 1.0.0 used for this release are licensed under Apache-2.0.

### Data and services

The catalog credits the following services for version 0.1.0.

- **CELLxGENE Discover API** was provided by Chan Zuckerberg Initiative (CZ CELLxGENE Discover). The successor extension’s NOTICE records CC BY 4.0 and calls for citation of the individual datasets used.

### Contributors

- Wanjun Gu, Baranzini Lab, UCSF: author

This extension's copyright line and licence are in `LICENSE` and `NOTICE`.

Curated and organized by Wanjun Gu, Baranzini Lab, UCSF.

## License

Apache-2.0. See `LICENSE` and `NOTICE`.
