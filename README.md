# Inbox Helper

People-team request triage tool for **Calder & Pine Ltd**. It classifies staff requests from a CSV file into a single category, flags urgency, and writes the results to `output.csv`.

## Project Structure

- `inbox-helper/classify.py` — Python 3 CLI script that classifies CSV requests or read-only `.txt` note folders.
- `inbox-helper/SKILL.md` — Skill specification and edge-case rules for the Inbox Helper workflow.
- `Process_Brief.docx` — Project brief and mandatory business rules.
- `Owner_Report.docx` / `Submission_Report.docx` — Project reports.
- `test_requests.csv` / `output.csv` — Sample/test input and generated output.
- `connector_success.png` / `test_results.png` — Verification screenshots.

## Usage

### Classify a CSV file

```bash
python3 inbox-helper/classify.py test_requests.csv output.csv
```

### Classify a read-only notes folder

Reads all `*.txt` files in `<folder>` (skipping `readme.txt`) and prints the classification and urgency for each without modifying the folder:

```bash
python3 inbox-helper/classify.py --notes <folder>
```

## Input & Output Format

- **Input CSV**: Must contain `request_id`, `date`, `sender`, and `text` columns. Only `text` is used for classification and urgency; input files are never modified.
- **Output CSV**: Written with exact columns `request_id,category,urgent`, one row per request in the original order.

## Classification & Urgency Rules

Requests are classified into exactly one of the following categories:

| Category | Covers |
| --- | --- |
| `Leave` | Booking, cancelling, or carrying over leave; leave balances |
| `Payroll` | Payslips, missing payments, bank detail changes |
| `Equipment` | Broken or needed hardware (e.g. laptop, keyboard, headset, mouse, monitor) |
| `Policy question` | General company rules (e.g. working abroad, training budget) |
| `unsure` | Requests that do not match any of the four categories |

- **Two-category tie-breaker**: When multiple categories match, the one named first in the text wins.
- **Typo tolerance**: Single-word keywords match with a similarity ratio of `0.8` or higher.
- **Urgency**: `yes` only if the text contains the word `urgent` or `today` (case-insensitive); otherwise `no`.
