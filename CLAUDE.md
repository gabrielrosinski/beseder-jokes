# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Python web scraper that monitors the Beseder website (https://beseder.me/assoshiejted-stress) for new articles and sends notifications via Telegram bot. The scraper uses article hashing to detect new content and stores scraped data in JSON format.

## Core Architecture

- **BesederScraper class** (`scraper.py:11`): Main scraper implementation with methods for loading/saving articles, web scraping, Telegram notifications, and duplicate detection
- **Article hashing system** (`scraper.py:37`): Uses MD5 hash of title + first 100 chars of content to identify unique articles
- **Telegram integration**: Sends formatted notifications for new articles using bot API
- **JSON persistence**: Stores scraped articles in `scraped_articles.json` with metadata

## Environment Setup

**Dependencies**:
```
requests==2.31.0
beautifulsoup4==4.12.2
python-dotenv==1.0.0
```

**Environment variables** (create `.env` file):
```
TELEGRAM_BOT_TOKEN=your_bot_token
TELEGRAM_CHAT_ID=your_chat_id
```

## Common Development Commands

**Manual execution**:
```cmd
python scraper.py
```

**Install dependencies**:
```cmd
pip install -r requirements.txt
# or for user-level install:
pip install --user -r requirements.txt
```

**Setup automated scheduling**:
```cmd
python setup_scheduler.py
```

**Automated dependency installation**:
```cmd
python install_dependencies.py
```

## Key Files

- `scraper.py`: Main scraping logic and Telegram integration
- `setup_scheduler.py`: Windows Task Scheduler automation (creates daily 9 AM task)
- `install_dependencies.py`: Automated dependency installer with fallback options
- `scraped_articles.json`: Persistent storage for scraped articles (auto-generated)
- `.env`: Environment variables for Telegram credentials

## Web Scraping Implementation

The scraper uses adaptive HTML parsing with fallback strategies:
1. First attempts to find articles via common CSS class patterns
2. Falls back to header tag scanning if no articles found
3. Extracts title, content (first 500 chars), and links
4. Limits to first 10 articles per scrape

## Telegram Bot Configuration

Bot messages include:
- Article title with newspaper emoji
- Content preview (first 200 chars)
- Direct link to full article
- Uses HTML parse mode for formatting