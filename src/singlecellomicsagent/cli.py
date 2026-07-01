"""Command-line entry point for SingleCellOmicsAgent."""

import logging
import os

from singlecellomicsagent.server import main as server_main

logger = logging.getLogger("SingleCellOmicsAgent")


def main() -> None:
    log_level = os.getenv("SINGLE_CELL_OMICS_LOG_LEVEL", "INFO")
    logging.basicConfig(level=getattr(logging, log_level.upper(), logging.INFO))
    logger.info("Starting SingleCellOmicsAgent")
    server_main(log_level=log_level)


if __name__ == "__main__":
    main()
