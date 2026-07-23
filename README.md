# PubMed Literature Digest

A configurable daily PubMed email digest. It searches for papers published in the last day, creates an HTML summary, and sends it through your SMTP provider.

The repository is a template: it contains no email credentials, recipient addresses, personal queries, logs, delivery records, or machine-specific task settings.

## Quick Start

Requires Python 3.8 or later.

```powershell
git clone https://github.com/YOUR-ACCOUNT/literature-digest-template.git
cd literature-digest-template
python -m pip install -r requirements.txt
Copy-Item .env.example .env
notepad .env
python main.py
```

Set `SENDER_EMAIL`, `SENDER_PASSWORD`, `RECEIVER_EMAIL`, and `PUBMED_QUERY` in `.env`. Use an SMTP app password where your provider requires one. The `.env` file is ignored by Git.

## Configuration

| Setting | Purpose |
| --- | --- |
| `PUBMED_QUERY` | Any valid PubMed query, such as `cancer AND immunotherapy` |
| `PUBMED_RETMAX` | Maximum papers returned per run; defaults to `50` |
| `DELIVERY_TIME` | Local daily schedule in `HH:MM`, for example `12:00` |
| `EMAIL_SUBJECT` | Subject line; `{date}` is replaced with the current date |
| `BRAND_TITLE`, `BRAND_EMOJI`, `BRAND_KEYWORD` | Email title and visible topic label |
| `TRANSLATE_ENABLED` | Set `true` to include Chinese abstract translations |

The script permits one successful email per calendar day. A startup after the configured time sends a missed digest; a startup before that time skips delivery; subsequent runs on the same day skip duplicate delivery. The local record is stored in `.delivery_state.json`, which Git ignores.

## Windows Scheduling

Use Windows Task Scheduler to run `main.py` every day at the same `DELIVERY_TIME`. Enable **Run task as soon as possible after a scheduled start is missed** and add an **At startup** trigger. The program itself handles the timing and duplicate-send checks, so the startup trigger only catches up when appropriate.

Use the actual full paths on your computer. Do not commit a task XML export or local scheduling script if it contains account names or local paths.

## PubMed Query Examples

```text
"meta-analysis"[Publication Type]
cancer AND (immunotherapy OR CAR-T)
Smith J[Author] AND 2024[dp]
```

See the [PubMed search documentation](https://pubmed.ncbi.nlm.nih.gov/help/#search-tags) for the full syntax.

## Tests

```powershell
python -m unittest discover -s tests -v
```

## Privacy Notes

Before pushing changes, inspect `git status` and `git diff --cached`. Never add `.env`, logs, `.delivery_state.json`, email addresses, SMTP passwords, or task exports containing local usernames and paths.

## License

MIT
