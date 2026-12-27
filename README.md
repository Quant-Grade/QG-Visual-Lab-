# Visual Lab

[Quant-Grade](https://github.com/Quant-Grade)  /  [Field guide](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md)  /  Research interfaces

I built Visual Lab to compare two paper desks without asking either to run again. The hard part of the display is keeping a missing result visibly different from a result of zero.

[**Download the offline demo**](https://raw.githubusercontent.com/Quant-Grade/QG-Visual-Lab-/main/demo.html) · [Project ZIP](https://github.com/Quant-Grade/QG-Visual-Lab-/archive/refs/heads/main.zip) · [Engineering notes](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/visual-lab.md)

## Three scored attempts out of 60. One out of 59.

The original display compares two Market Agents ledgers. Only four attempts across the two desks had a scored outcome. These counts describe how much evidence reached the scoreboard. They tell us nothing about the win rate.

![In a historical display, three of 60 attempts on one desk and one of 59 on the other were scored. Bright marks count scored attempts.](docs/decision.svg)

In the public exercise, compare **Quiet desk** with **Flat desk**. One has no scores. The other has two outcomes that cancel out. The sample runs offline without access to either private ledger.

## Read the denominator first

The reader checks that the ledger belongs to the intended desk, takes a read-only snapshot and preserves the original status of each recent record. Stop, target and timeout are terminal outcomes with simulated profit or loss. Rejected proposals, missing inputs and unscored attempts should have no numeric return.

The historical sample above is too small to rank the desks. Dividing total returns by attempts would also give a different answer from the average across completed simulations.

<details>
<summary>Inspect the responsibilities</summary>

- **Ledger read** · Read each account under its own owner identity and capture the time of the read.
- **Projection** · Keep lifetime results separate from the recent window of up to 20 records.
- **Export** · Pair the static page with its exact machine-readable snapshot before comparing generations.

</details>

## Why the timestamp is visible

The human view and the machine-readable snapshot are separate files. Each can be replaced cleanly while an interrupted refresh leaves them on different generations. Compare the snapshot identity and ledger-read time before treating a difference as a change in performance. An operator proposal on the page remains a proposal.

## Put a zero beside a missing result

Save [demo.html](demo.html) with **Download raw file** and open it locally. Choose **Inspect the sample input** to compare the saved cases with the [Python exercise](demo.py).

![Quiet desk — No scored attempts](art/first.svg)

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

Compare a quiet desk with a flat desk. Only one can report an average of zero. Now ask whether both displays tell you how many attempts qualified.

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

</details>

---

Market Agents supplies the specialist ledger records behind the original comparison. This demo works from fixtures.

**Continue to [Market Agents](https://github.com/Quant-Grade/QG-Market-Agents-)** · [All studies](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md) · [RaveBear](https://github.com/Quant-Grade)
