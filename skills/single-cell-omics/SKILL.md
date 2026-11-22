---
name: single-cell-omics
description: "Moved: use cellxgenecensusagent instead. This skill no longer holds instructions."
---

# single-cell-omics has moved

This skill was bundled with SingleCellOmicsAgent. Its content now lives in `cellxgenecensusagent`. Install `cellxgenecensusagent` from BAAM in Biorouter and use it instead.

SingleCellOmicsAgent is now part of CellxGeneCensusAgent (BAAM id cellxgenecensusagent). This extension gets no further updates. Why: Its cellxgene lookups are now part of CellxGeneCensusAgent. The local Python, Rscript and uv command runner is removed: use the Developer shell. Use instead: Install CellxGeneCensusAgent from BAAM. Run local Scanpy or Seurat code with the Developer extension.
