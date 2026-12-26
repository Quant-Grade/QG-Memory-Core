# Memory Core

**[Quant-Grade](https://github.com/Quant-Grade) / RaveBear**   ·   Persistent memory, retrieval and recovery

A correction reached the document store just before a crash. The index still points at yesterday’s text. What should the next session read?

[**Download the offline demo**](https://raw.githubusercontent.com/Quant-Grade/QG-Memory-Core/main/demo.html) · [Project ZIP](https://github.com/Quant-Grade/QG-Memory-Core/archive/refs/heads/main.zip) · [Engineering notes](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/memory-ready.md)

![Staged correction — Finish publication](art/first.svg)

## Try the public edition

Save [demo.html](demo.html) with **Download raw file** and open it locally. The browser compares 6 synthetic scenarios evaluated by the [Python model](demo.py). Use **Inspect the sample input** to see the values behind each decision.

Move from a staged correction to a stale index. Then introduce a competing revision. Recovery can rebuild the index for the committed revision, but blindly promoting the staged copy would lose somebody else’s edit.

![Stale index — Rebuild index](art/compare.svg)

| Scenario | Expected result |
| --- | --- |
| Staged correction | Finish publication |
| Stale index | Rebuild index |
| Competing revision | Keep competing edit |
| Reconciled | Ready to read |
| Newer checkpoint | Ready to read |
| Index ahead | Rebuild index |

Revision numbers stand in for immutable documents. The recovery plan is read-only and operates on sample state.

## Run it with your own inputs

Use Python 3.11 or later in the extracted project directory. The examples use the standard library.

```sh
python demo.py
python -m unittest -v
```

For a custom run, copy the following input into `trial.json`, change one value and run `python demo.py --input trial.json`. Keep the same field names and types.

```json
{
  "base": 7,
  "pending": 8,
  "current": 7,
  "indexed": 7,
  "checkpoint": 21
}
```

[The tests](test_demo.py) check the expected outcomes in [cases.json](cases.json), repeat each evaluation and verify that the input stayed intact. The offline view contains the original examples and does not read your custom file.

---

**Inside the wider project** · The following design notes cover the source project. Any historical results refer to those earlier builds.

## How a correction survives a restart

The local document store accepts a correction as a new revision. Readers can ask for the current view or examine history. The assignment has a separate checkpoint. Changing a paragraph in the knowledge base should never advance the assignment that happens to mention it.

## The gap between two writes

The publisher stages a plan against the current generation and saves an identifier for its contents. It updates the document store, records the resulting generation and clears the pending plan. A crash can fall between any two of those writes. On recovery the useful question is whether the observed generation and content agree with the original plan.

If the store is still at the original version, the operation may be eligible to run. If it already contains the expected replacement, reconcile the missing confirmation. If a different author has supplied a third revision, preserve it and stop. Even a perfectly repeatable operation can be wrong when the starting document has changed.

| Component | What to check |
| --- | --- |
| **Document import** | Keep the source revision, owner and correction history together. |
| **Retrieval** | Separate current and historical views. A hybrid index must correspond to the intended generation. |
| **Continuity** | A saved mission revision tells the next session where to resume even if search results change. |

## A search result can outlive the watcher

The source includes separate health, synchronization, search and resume paths. The documented watcher can be stale after 180 seconds. A successful search can still return yesterday’s indexed passage. For a time-sensitive question, inspect the source revision and the last successful ingestion independently.
