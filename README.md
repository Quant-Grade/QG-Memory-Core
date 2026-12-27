# Memory Core

[Quant-Grade](https://github.com/Quant-Grade)  /  [Field guide](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md)  /  Knowledge infrastructure

A correction reaches the document store just before a crash. Search still finds yesterday’s text. I built Memory Core to recover the current document without moving the assignment past its last accepted step.

[**Download the offline demo**](https://raw.githubusercontent.com/Quant-Grade/QG-Memory-Core/main/demo.html) · [Project ZIP](https://github.com/Quant-Grade/QG-Memory-Core/archive/refs/heads/main.zip) · [Engineering notes](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/memory-ready.md)

## Two things have to survive a restart

Search is a derived view. If publication succeeds and indexing stops, the original record is the recovery point. Mission progress lives in its own checkpoint.

![Document versions 7, 8 and 9 require different recovery actions with the same index and task checkpoint.](docs/decision.svg)

In the synthetic recovery cases, a writer planned revision 8 against revision 7. Finding revision 9 means someone else got there first. The sample models the choice of recovery action without touching a real store.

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

## Recover a staged edit

Save [demo.html](demo.html) with **Download raw file** and open it locally. Choose **Inspect the sample input** to compare the saved cases with the [Python exercise](demo.py).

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

Hold the checkpoint still and advance the document. Rebuild a stale index only after checking whether another writer has already published a different revision.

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
