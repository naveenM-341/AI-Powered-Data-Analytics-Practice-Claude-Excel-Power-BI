# Legal document extraction webinar pack

100 fictional legal case dossiers, six pages each, approximately 1,500 words per file. This is realistic simulated practice data, not live client data. All people, companies, forums, proceedings and schedules are invented. No statutes or case law are represented as authoritative.

## Folder use
1. Give your AI tool ONLY 01_Messy_Source_PDFs. Start with 3 files, then use the complete folder through an AI coding tool with local folder access. A chat upload may not accept all 100 files together.
2. Keep 02_Instructor_Answer_Key private until the demonstration finishes. It includes the expected 100-row, 30-column Excel table and CSV.
3. Use 03_Demo_Tools for the prompt and a working Python extraction example. The example reads PDF text, not the answer key. It also creates an evidence JSON containing page numbers and original values.
4. Compare your output with the answer key. Import the clean output into Excel or Power BI.

## Messiness and predictable structure
Each file contains intake, agreement, reconciliation, hearing, evidence and current-instruction sections. Field labels and names vary in casing and spacing. Dates use day-first slashes, hyphens, dots and month names. Amounts use INR, Rs., commas and /-. Narrative includes superseded claim estimates and an earlier proposed hearing date. Use the current labelled amounts and dates. These are searchable PDFs; OCR is not required. Structural labels intentionally remain predictable so a beginner can see the pattern and a coding tool can automate it reliably.

## Suggested 30 minute demonstration
0-5: Open one file; locate claim on page 3, next listing on page 4 and status on page 6.
5-10: Ask the AI to extract three cases and show evidence pages.
10-18: Process all 100 PDFs; generate Excel and CSV; ask for missing-field and duplicate checks.
18-23: Compare against the instructor answer key. Demonstrate why adding settlement offers to payments is wrong.
23-30: Build visuals by city, case category, priority and status; show claim, payments, outstanding balance and listing calendar.

## Power BI ideas
Cards: case count, total claims, received payments, outstanding principal, fee budget, proposed settlements.
Charts: outstanding by city and type; cases by status and priority; next listings by month; missing evidence by type.
Table: matter, client, respondent, next listing, response date, next action, source filename.
Use a date slicer rather than TODAY-based overdue cards: the synthetic schedule is fixed in 2026 and is not a live task register.
Do not sum settlement proposals with receipts. Currency is INR throughout.

## Included checks
All 100 PDFs opened and their six pages were text-extracted. Each page has over 180 words. All matter IDs are unique. All claim-minus-payment balances reconcile. Excel reopens successfully. The bundled extractor is checked against all 3,000 expected cells with whitespace/case normalisation for text. Validation_Report.json records document hashes and word counts.
