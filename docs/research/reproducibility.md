# Reproducibility protocol

A benchmark result is publishable only when the run records:

- immutable source revision;
- environment and dependency lock;
- hardware or execution backend;
- complete configuration;
- all random seeds;
- raw event ledger;
- baseline versions and parameters;
- repeated runs and uncertainty intervals;
- artifact checksums;
- script that regenerates tables and plots.

## Recommended workflow

1. commit the experiment configuration;
2. create a clean environment;
3. run validation and unit tests;
4. execute repeated seeded trials;
5. preserve raw outputs;
6. generate aggregates from raw outputs;
7. document exclusions and failed runs;
8. publish the exact command and commit SHA.
