# Google Review Replier

An AI assistant that drafts polite, professional replies to Google reviews for small businesses in Serbia, and lets the owner approve or edit each reply from their phone (Telegram) before it is posted.

Built and tested with a demo art gallery.

<!-- TODO: add a screenshot of the Telegram group with the Odobri / Ispravi buttons -->
![Telegram approval screenshot](docs/telegram.png)

## What it does

- **Fetches new reviews** (demo reviews by default, or the real Google Business Profile API)
- **Triage:** 1–2 star reviews are marked *urgent*. They get no AI draft; instead the owner is alerted in Telegram and replies personally.
- **AI drafts** a reply in Serbian for every other review (OpenAI API), always in the formal "Vi" form and signed by the business
- **Quality checks:** every draft must have a signature, 2–4 sentences, and no forbidden words (no refund offers, no "ok"). Drafts that fail are held back.
- **Phone approval:** drafts are sent to a Telegram group with **Odobri** (approve) and **Ispravi** (edit) buttons. For Ispravi, the owner simply replies with the corrected text.
- **Posts** approved replies back to Google

## How it works

```mermaid
flowchart LR
    A[New reviews] --> B{1-2 stars?}
    B -- yes --> C[Urgent alert to Telegram<br/>owner replies personally]
    B -- no --> D[AI draft - OpenAI]
    D --> E{Quality checks}
    E -- fail --> F[failed_checks]
    E -- pass --> G[Telegram group<br/>Odobri / Ispravi]
    G --> H[approved]
    H --> I[Posted to Google]
```

Each review moves through statuses in a SQLite database:
`new → drafted → sent → approved → posted` (or `urgent → urgent_notified`, or `failed_checks`).

`main.py` runs the whole pipeline every 30 minutes and checks Telegram for button taps every 3 seconds.

## Tech stack

Python 3.12 · SQLite · OpenAI API · Telegram Bot API · Google Business Profile API · pytest · Docker · GitHub Actions CI

## Run it locally

```bash
git clone https://github.com/<aleksakrstovicrs-hub>/google-review-replier.git
cd google-review-replier
python -m venv .venv
.venv\Scripts\activate          # Windows (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and fill in your own values:

| Variable | What it is |
|---|---|
| `OPENAI_API_KEY` | Your OpenAI API key |
| `OPENAI_MODEL` | Model used for drafts |
| `TELEGRAM_BOT_TOKEN` | Token from @BotFather |
| `TELEGRAM_CHAT_ID` | ID of the Telegram group (negative number) |
| `REVIEW_SOURCE` | `fake` (demo, default) or `google` |
| `GOOGLE_*` | Only needed when `REVIEW_SOURCE=google` |

Then:

```bash
python database.py           # create the database
python load_fake_reviews.py  # load the 8 demo reviews
python main.py               # start the bot
```

## Run it with Docker

```bash
docker build -t review-replier .
docker run --rm --env-file .env review-replier
```

## Tests

```bash
pytest
```

GitHub Actions runs a syntax check, the tests and a Docker build on every push.

## Demo vs real Google

By default the app uses **8 fake reviews** so anyone can try it without a Google business account. In demo mode, posting a reply just prints `[demo] Would post to ...`.

The Google integration (`google_reviews.py`: OAuth token refresh, fetching reviews, posting replies via the Business Profile API v4.9) is written but **not tested against a live account**, because API access requires Google's approval. To use it, set `REVIEW_SOURCE=google` and fill in the `GOOGLE_*` values.

## What I learned

<!-- - my first time using git, SQL databases, Docker and CI -->
<!-- - working with real APIs (OpenAI, Telegram), JSON, GET vs POST -->
<!-- - designing a status flow so nothing is sent twice -->
<!-- - the hardest bug I fixed and how: Telegram kept sending old button taps again, so the bot asked to edit the same review over and over. I fixed it in two ways: I used `offset` in getUpdates so Telegram knows which updates I already handled, and I added `AND status = 'sent'` to my SQL updates so a review can only be approved once, even if the same tap arrives twice. -->

## Future ideas

- Viber instead of Telegram (more popular in Serbia)
- Let the owner re-draft or fix `failed_checks` drafts
- Keep the database in a Docker volume so it survives restarts
