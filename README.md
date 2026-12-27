# Memory Core

[Quant-Grade](https://github.com/Quant-Grade)  /  [Field guide](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md)  /  Knowledge infrastructure

I built Memory Core around two independent questions. Which document is current, and where did the previous session leave the job? A document correction can change the first answer without moving the second.

[**Download the offline demo**](https://raw.githubusercontent.com/Quant-Grade/QG-Memory-Core/main/demo.html) · [Project ZIP](https://github.com/Quant-Grade/QG-Memory-Core/archive/refs/heads/main.zip) · [Engineering notes](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/memory-ready.md)

## Two things have to survive a restart

Search is a derived view. If publication succeeds and indexing stops, the original record is the recovery point. Mission progress lives in its own checkpoint.

![Correction → Revision → Index → Retrieval. Revision saved. Index behind. Rebuild search view.](docs/decision.svg)

**Local retrieval and recovery design · revision model.** The design notes describe the wider project. The public exercise isolates one behavior with sample data. Operational inputs and the wider implementation stay private.

The local document store accepts a correction as a new revision. Readers can ask for the current view or examine history. The assignment has a separate checkpoint. Changing a paragraph in the knowledge base should never advance the assignment that happens to mention it.

## The gap between two writes

The publisher stages a plan against the current generation and saves an identifier for its contents. It updates the document store, records the resulting generation and clears the pending plan. A crash can fall between any two of those writes. On recovery the useful question is whether the observed generation and content agree with the original plan.

If the store is still at the original version, the operation may be eligible to run. If it already contains the expected replacement, reconcile the missing confirmation. If a different author has supplied a third revision, preserve it and stop. Even a perfectly repeatable operation can be wrong when the starting document has changed.

<details>
<summary>Inspect the responsibilities</summary>

- **Document import** · Keep the source revision, owner and correction history together.
- **Retrieval** · Separate current and historical views. A hybrid index must correspond to the intended generation.
- **Continuity** · A saved mission revision tells the next session where to resume even if search results change.

</details>

## A search result can outlive the watcher

The source includes separate health, synchronization, search and resume paths. The documented watcher can be stale after 180 seconds. A successful search can still return yesterday’s indexed passage. For a time-sensitive question, inspect the source revision and the last successful ingestion independently.

## Try the public edition

Save [demo.html](demo.html) with **Download raw file** and open it locally. The browser compares 6 synthetic scenarios evaluated by the [Python model](demo.py). Use **Inspect the sample input** to see the values behind each decision.

![Staged correction — Finish publication](art/first.svg)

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

**Look closer.** Hold the checkpoint still and advance the document. Rebuild a stale index only after checking whether another writer has already published a different revision.

### Run locally

Use Python 3.11 or later in the extracted project directory. The examples use the standard library.

```sh
python demo.py
python -m unittest -v
```

<details>
<summary>Change the input and check the result</summary>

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

</details>

---

Compare the checkpoint with the source identity that Agent Foundation checks at the start of a turn.

**Continue to [Agent Foundation](https://github.com/Quant-Grade/QG-Agent-Foundation)** · [All studies](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md) · [RaveBear](https://github.com/Quant-Grade)
