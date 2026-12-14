# ZenFeed feed fetcher

Reads the RSS feeds in `news_sites.json` every 2 hours and stores new articles in MongoDB, where the [ZenFeed backend](https://github.com/tayyab-ash/rssBackend) reads them.

## Setup

You need Python 3.11 or 3.12 and MongoDB running locally.

```bash
python3.12 -m venv env
source env/bin/activate
pip install -r requirements.txt
python main.py
```

It uses the local MongoDB by default. Set `MONGODB_URI` and `NEWS_DB_NAME` in the shell to use another one.
