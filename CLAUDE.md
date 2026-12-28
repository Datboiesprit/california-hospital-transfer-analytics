# CLAUDE.md

## How to work with me
- I'm learning. Before writing any code, explain your plan in plain English and wait for my OK.
- Make one small change at a time (one feature per branch / pull request).
- After each change, explain what each new or changed function does, and why you chose this approach over an alternative.
- Add an entry to DECISIONS.md for every design choice: what we built, the alternative we rejected, and why.
- Don't refactor or "clean up" code I didn't ask you to touch.

## Project facts
- Pipeline order: fetch_hospitals.py → add_geography.py → load_to_duckdb.py → generate_synthetic.py → run_analysis.py
- Hospitals are real (CMS API); patients and transfers are synthetic. Never describe seeded patterns as real-world findings.
- hospital_id and zip_code must always stay text (leading zeros).

## Testing
- Tests live in tests/ and run with: python -m pytest
- Write tests for new code and run them before saying you're done.
- Tests must never call the real CMS or Census APIs. Use fake data.

## Safety
- Never commit secrets. Use a git-ignored .env file.
- Don't delete files or data without asking me first.