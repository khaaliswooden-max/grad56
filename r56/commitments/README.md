# R56 Commitment Ledger

The ledger is how R56 benchmarks the future. A vendor's promise to a community is recorded the day it is made, with a metric, a target and a deadline. When the deadline passes, the delivered value is recorded beside it and the promise is scored kept or missed. A vendor's commitment score is the share of its due promises kept on time.

Rules:

- Only promises that exist in a public record (an agreement, a grant award, a filing, a recorded vote) or that the vendor submits and can document.
- Every row cites its source document. No source, no row.
- Promises are institutional: no row names a resident.
- A promise is never edited after it is recorded. Amendments are new rows that point to the original (`supersedes`).

Files:

- `schema.yaml` defines a row.
- `commitments.csv` holds the rows. It is empty until the first sourced promise is recorded; R56 does not seed it with examples or estimates.
