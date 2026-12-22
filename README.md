# Example invoices for Split174

Files for trying [Split174](https://github.com/ron-42/Split174), which sorts a software invoice into US tax
buckets and shows the work behind each dollar.

**The invoices, clients, hours and amounts are made up. The pull requests are real and public.** The
people who wrote them have nothing to do with this project and never sent these invoices. Their
usernames are here only because the app needs to know whose pull requests to expect.

Each folder has:

| File | What it is |
| --- | --- |
| `invoice.csv`, `invoice.pdf` | The same invoice, twice. The PDF needs live mode |
| `timelog.csv` | The hours behind it, with pull request numbers |
| `details.json` | What to type in the rest of the form |

## Run one

Start [Split174](https://github.com/ron-42/Split174) first. Then, in this folder:

```sh
python3 run.py 1          # or 2, or 3. Sends the CSV and prints a link
python3 run.py 1 --pdf    # the PDF, in live mode
python3 check.py          # checks that every example adds up
```

Or open **New split** in the app, add the files yourself, and copy the fields from `details.json`.

Each one makes about 20 to 30 calls to GitHub. Without a token you get 60 an hour, so set
`GITHUB_TOKEN` in the app's `.env` first. The [app's README](https://github.com/ron-42/Split174#tokens-and-keys)
says how, and which kind.

In test mode the stand-ins only look at words, so don't trust their labels. In live mode each one cost
$0.17 to $0.26 when we ran them.

## What to look for

**1, `tortoise-orm`, simple. $3,425.00.** The retainer has no hours, so the app must ask what it was
for. The call with the client has no pull request, so it rests on the contractor's word.

**2, `ky`, two lines. $3,960.00.** Each time entry names its line, so the app never asks which line
it belongs to. The two lines must add up on their own.

**3, `tortoise-orm`, tricky. $3,374.99.**

- `#1865` was opened by someone else. The CPA report must say so.
- `#1884` is a type-hint refactor too big to read in full, so it must become a question.
- The Austin workshop was in the US, so its $280.00 is left out of the calculation.
- The laptop stand and the credit have no work behind them, so the app asks about both.

There are no "right answers" here for the tax buckets. That is what the hand-labelled test set is for.

## Make your own

Copy a folder and change the files. Hours in the time log should add up to the hours billed.
