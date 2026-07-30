# Experiments

Every experiment should be reproducible from a committed configuration and should emit:

- configuration snapshot;
- source commit SHA;
- random seed;
- environment metadata;
- raw event ledger;
- aggregate metrics;
- plots generated from raw outputs rather than edited manually.

Generated outputs belong in `experiments/results/`. Large artifacts should be stored in an external artifact system and referenced by checksum.
