# Landing Zone

This folder simulates the source system that delivers Formula 1 files to the lakehouse. In a real pipeline these files would arrive from an API or an upstream system. Here they are uploaded by hand.

## Layout

```
landing-zone/
├── 2025-01/
│   ├── circuits.csv
│   ├── races.csv
│   ├── constructors.json
│   ├── drivers.json
│   ├── results/results_<year>.json      # one file per season, 1950 to 2025
│   └── sprints/sprints_<year>.json      # one file per sprint season, 2021 to 2025
├── 2025-02/
│   └── ...
└── ...
```

Each `YYYY-NN` folder is one batch. The batch name is the identifier the incremental pipeline uses.

## Batches

| Batch | Contents |
|---|---|
| `2025-01` | Full historical load: all circuits, races, constructors, drivers, results (1950 to 2025), and sprints |
| `2025-02` to `2025-24` | Incremental batches, each with the same file set as `2025-01` (circuits, races, constructors, drivers, results, sprints) |

The incremental pipeline processes these in order, one batch per orchestration run. Each batch folder is a self-contained drop, so the pipeline does not depend on the contents of other batches.

## Rules

- **Never edit a batch after it has been loaded.** Bronze keeps the source as delivered, so changing a file breaks the audit trail.
- To correct bad data, add a new batch instead.
- Files are read from the Unity Catalog volume `/Volumes/formula1_incr/landing/files` (incremental) or `/Volumes/formula1/landing/files` (full refresh). Upload a batch folder there before running the pipeline.
