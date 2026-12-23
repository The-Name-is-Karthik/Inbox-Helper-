---
name: inbox-helper
description: Sorts People-team staff requests (requests.csv) into Leave, Payroll, Equipment or Policy question, flags urgency, and writes output.csv. Use when asked to triage, classify or sort the HR/People inbox, staff requests, or to produce output.csv with request_id, category, urgent for Calder & Pine Ltd.
---

# Inbox Helper (Calder & Pine Ltd, People team)

## Triggers
Use when the user asks to triage, sort, classify or tag staff requests from `requests.csv`, or asks for `output.csv` with `request_id, category, urgent`.

## Input
`requests.csv` with columns `request_id, date, sender, text`. Only `text` drives the result. Never edit this file or `business_card.txt`.

## Steps
1. Read `requests.csv` (read-only).
2. For each row, choose exactly ONE category from the list below using the text.
3. Set `urgent` from the text only.
4. Write `output.csv` in the same folder as the input: one row per request, same `request_id` values, same order.
5. Run `python3 classify.py requests.csv output.csv` (script in this skill folder) to do steps 2-4, then spot-check a few rows.

### Categories (use only these four)
| Category | Covers |
|---|---|
| Leave | booking, cancelling, carrying over leave; leave balances |
| Payroll | payslips, missing payments, bank detail changes |
| Equipment | broken or needed hardware (laptop, keyboard, headset) |
| Policy question | general company rules (working abroad, training budget) |

### Urgent
`yes` only if the text contains the word "urgent" or "today" in any capitalisation. Otherwise `no`. ASAP, "now", "immediately" and similar do NOT count. Do not infer from tone, sender or date.

## Connected source (read-only)
If the user points to a connected folder (e.g. Drive/Gmail export, or `Sample_Connector_Folder` when no real account is connected), run `python3 classify.py --notes <folder>`. It only reads `*.txt` notes (skipping README) and prints a category for each; it never writes to that folder. Notes that fit none of the four (e.g. customer pricing or invoice questions) must come back `unsure`.

## Edge cases
- **Fits two categories:** pick the main one, the category of what the person wants done or answered. When both are real requests, the one named first wins. Example: "Please update my bank details before December payroll" is Payroll (the action is a bank change). Apply the same rule every time.
- **Typos:** single-word typos (e.g. "payslp") still match their keyword (similarity 0.8 or higher).
- **Other languages:** keywords are English. Foreign words like "urgente" do NOT count as urgent (only "urgent"/"today"); a request with no English keyword is `unsure`.
- **Fits none of the four:** write `unsure`. Never invent a category.
- **Month or date words** ("next month", "the new year", "March") never change the category.
- **Urgent wording inside a longer text** ("Urgent, please.", "I need it today.", "Please answer today.") counts as yes.
- **Missing or blank text:** category `unsure`, urgent `no`.
- Every request gets exactly one category; never skip, merge or duplicate rows.

## Never
- Never invent categories or business rules.
- Never modify the input files.
- Never mark urgent from any word other than "urgent" or "today".
- Never change the column names or order.
- Never write a separate review file; mention ambiguous or unsure rows in chat only.

## Output format
`output.csv`, header exactly: `request_id,category,urgent`

```
request_id,category,urgent
R001,Policy question,no
R005,Equipment,yes
```
Category is one of `Leave`, `Payroll`, `Equipment`, `Policy question`, `unsure`. Urgent is lowercase `yes` or `no`.
