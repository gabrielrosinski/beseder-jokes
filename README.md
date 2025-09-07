# Beseder Article Scraper

A Python script that scrapes articles from beseder.me/assoshiejted-stress and sends new articles to a Telegram bot.

## Windows Setup Instructions

### Prerequisites

1. **Install Python** (if not already installed):
   - Download Python from https://python.org/downloads/
   - During installation, check "Add Python to PATH"
   - Verify installation: open Command Prompt and run `python --version`

2. **Install dependencies**:
   ```cmd
   pip install -r requirements.txt
   ```
   
   If you get permission errors, try:
   ```cmd
   pip install --user -r requirements.txt
   ```

### Telegram Bot Configuration

1. **Create a Telegram bot**:
   - Message @BotFather on Telegram
   - Send `/newbot` and follow the instructions
   - Save the bot token you receive

2. **Get your Chat ID**:
   - Send any message to your new bot
   - Visit: `https://api.telegram.org/bot<YOUR_BOT_TOKEN>/getUpdates`
   - Look for your chat ID in the response

3. **Update the `.env` file**:
   ```
   TELEGRAM_BOT_TOKEN=your_actual_bot_token
   TELEGRAM_CHAT_ID=your_actual_chat_id
   ```

## Usage

### Manual Run
```cmd
python scraper.py
```

### Automated Daily Scheduling
To set up automatic daily scraping:

1. **Run the scheduler setup** (as Administrator for best results):
   ```cmd
   python setup_scheduler.py
   ```

2. **The scheduler will**:
   - Create a Windows Task Scheduler entry
   - Run the scraper daily at 9:00 AM
   - Create a batch file for execution

### Troubleshooting

- **"python not recognized"**: Add Python to your PATH environment variable
- **Permission denied**: Run Command Prompt as Administrator
- **Import errors**: Make sure all dependencies are installed with `pip install -r requirements.txt`

## How It Works

The scraper will:
- Scrape articles from the website
- Check against existing articles in `scraped_articles.json`
- Send new articles to your Telegram bot
- Update the articles file with new entries

## Files

- `scraper.py` - Main scraping script
- `setup_scheduler.py` - Windows Task Scheduler setup
- `scraped_articles.json` - Storage for scraped articles (auto-generated)
- `.env` - Environment variables for tokens
- `requirements.txt` - Python dependencies