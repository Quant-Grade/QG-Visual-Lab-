# Visual Lab

**[Quant-Grade](https://github.com/Quant-Grade) / RaveBear**   ·   Quantitative research visualization

A blank desk, a flat desk and a missing ledger can all turn into a zero on a careless scoreboard. Only one has a measured return of zero.

[**Download the offline demo**](https://raw.githubusercontent.com/Quant-Grade/QG-Visual-Lab-/main/demo.html) · [Project ZIP](https://github.com/Quant-Grade/QG-Visual-Lab-/archive/refs/heads/main.zip) · [Engineering notes](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/visual-lab.md)

![Quiet desk — No scored attempts](art/first.svg)

## Try the public edition

Save [demo.html](demo.html) with **Download raw file** and open it locally. The browser compares 7 synthetic scenarios evaluated by the [Python model](demo.py). Use **Inspect the sample input** to see the values behind each decision.

Compare a quiet desk with a breakeven result. Inspect the sample inputs to see which rows count toward the average. Then change the owner and watch the display withhold the score.

![Flat desk — Mean +0.00 cents](art/compare.svg)

| Scenario | Expected result |
| --- | --- |
| Quiet desk | No scored attempts |
| Flat desk | Mean +0.00 cents |
| Missing ledger | Unavailable |
| No attempts | Empty |
| Different owner | Unavailable |
| Malformed skip | Invalid record |
| Old outcome | Mean +9.00 cents |

Each eligible return uses synthetic whole cents. The display separates the recent twenty attempts from the lifetime denominator.

## Run it with your own inputs

Use Python 3.11 or later in the extracted project directory. The examples use the standard library.

```sh
python demo.py
python -m unittest -v
```

For a custom run, copy the following input into `trial.json`, change one value and run `python demo.py --input trial.json`. Keep the same field names and types.

```json
{
  "owner": "desk-A",
  "records": [
    [
      "skip",
      null
    ],
    [
      "missing",
      null
    ]
  ]
}
```

[The tests](test_demo.py) check the expected outcomes in [cases.json](cases.json), repeat each evaluation and verify that the input stayed intact. The offline view contains the original examples and does not read your custom file.

---

**Inside the wider project** · The following design notes cover the source project. Any historical results refer to those earlier builds.

## How a scoreboard can mislead

The lab turns two independent paper ledgers into a saved view. A reader can compare both desks without running either simulation. The first number I look for is the number of outcomes that qualified for a score. A dashboard full of attempts can hide a sample of one.

## Read the denominator first

The reader checks that the ledger belongs to the intended desk, takes a read-only snapshot and preserves the original status of each recent record. Stop, target and timeout are terminal outcomes with simulated profit or loss. Rejected proposals, missing inputs and unscored attempts should have no numeric return.

One historical display showed 60 and 59 attempts. Only three on the first desk and one on the second were scored. Dividing each result by all attempts answers a different question from averaging completed simulations. Neither desk had enough scored examples in that view to support a confident comparison.

| Component | What to check |
| --- | --- |
| **Ledger read** | Read each account under its own owner identity and capture the time of the read. |
| **Projection** | Keep lifetime results separate from the recent window of up to 20 records. |
| **Export** | Pair the static page with its exact machine-readable snapshot before comparing generations. |

## Why the timestamp is visible

The human view and the machine-readable snapshot are separate files. Each can be replaced cleanly while an interrupted refresh leaves them on different generations. Compare the snapshot identity and ledger-read time before treating a difference as a change in performance. An operator proposal on the page remains a proposal.
