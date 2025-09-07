import requests
from bs4 import BeautifulSoup
import json
import os
from datetime import datetime
import hashlib
from dotenv import load_dotenv

load_dotenv()

class BesederScraper:
    def __init__(self):
        self.url = "https://beseder.me/assoshiejted-stress"
        self.articles_file = "scraped_articles.json"
        self.telegram_bot_token = os.getenv('TELEGRAM_BOT_TOKEN')
        self.telegram_chat_id = os.getenv('TELEGRAM_CHAT_ID')
        
    def load_existing_articles(self):
        """Load existing articles from file"""
        if os.path.exists(self.articles_file):
            try:
                with open(self.articles_file, 'r', encoding='utf-8') as f:
                    content = f.read().strip()
                    if not content:
                        return []
                    return json.loads(content)
            except (json.JSONDecodeError, Exception) as e:
                print(f"Warning: Could not load existing articles file ({e}). Starting fresh.")
                return []
        return []
    
    def save_articles(self, articles):
        """Save articles to file"""
        with open(self.articles_file, 'w', encoding='utf-8') as f:
            json.dump(articles, f, ensure_ascii=False, indent=2)
    
    def get_article_hash(self, article):
        """Generate unique hash for article to detect duplicates"""
        content = f"{article['title']}{article['content'][:100]}"
        return hashlib.md5(content.encode('utf-8')).hexdigest()
    
    def scrape_articles(self):
        """Scrape articles from the website"""
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
            }
            response = requests.get(self.url, headers=headers)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            articles = []
            
            # Find article containers (adjust selectors based on actual HTML structure)
            article_elements = soup.find_all(['article', 'div'], class_=lambda x: x and ('post' in x or 'article' in x or 'content' in x))
            
            if not article_elements:
                # Fallback: look for common article patterns
                article_elements = soup.find_all(['h1', 'h2', 'h3'])
            
            for element in article_elements[:10]:  # Limit to first 10 articles
                title = ""
                content = ""
                link = ""
                
                # Extract title
                title_elem = element.find(['h1', 'h2', 'h3']) or element
                if title_elem:
                    title = title_elem.get_text(strip=True)
                
                # Extract content
                content_elem = element.find(['p', 'div']) or element.find_next(['p', 'div'])
                if content_elem:
                    content = content_elem.get_text(strip=True)[:500]  # First 500 chars
                
                # Extract link
                link_elem = element.find('a') or element.find_parent('a')
                if link_elem and link_elem.get('href'):
                    link = link_elem.get('href')
                    if not link.startswith('http'):
                        link = f"https://beseder.me{link}"
                
                if title and len(title) > 5:  # Only add if we have a meaningful title
                    article = {
                        'title': title,
                        'content': content,
                        'link': link,
                        'scraped_at': datetime.now().isoformat(),
                        'posted_to_telegram': False,
                        'posted_at': None,
                        'hash': ''
                    }
                    article['hash'] = self.get_article_hash(article)
                    articles.append(article)
            
            return articles
            
        except Exception as e:
            print(f"Error scraping articles: {e}")
            return []
    
    def send_to_telegram(self, article):
        """Send new article to Telegram bot"""
        if not self.telegram_bot_token or not self.telegram_chat_id:
            print("Telegram credentials not configured")
            return False
        
        try:
            message = f"{article['title']}\n\n"
            # if article['content']:
            #     message += f"{article['content'][:200]}...\n\n"
            if article['link']:
                message += f"🔗 Read more: {article['link']}"
            
            telegram_url = f"https://api.telegram.org/bot{self.telegram_bot_token}/sendMessage"
            payload = {
                'chat_id': self.telegram_chat_id,
                'text': message,
                'parse_mode': 'HTML'
            }
            
            response = requests.post(telegram_url, json=payload)
            response.raise_for_status()
            print(f"Article sent to Telegram: {article.get('title', 'Unknown title')}")
            return True
            
        except Exception as e:
            print(f"Error sending to Telegram: {str(e)}")
            return False
    
    def get_next_article_to_post(self, articles):
        """Find the oldest article that hasn't been posted yet"""
        unposted_articles = [
            article for article in articles 
            if not article.get('posted_to_telegram', False)
        ]
        
        if not unposted_articles:
            return None
            
        # Sort by scraped_at to get the oldest first
        unposted_articles.sort(key=lambda x: x.get('scraped_at', ''))
        return unposted_articles[0]
    
    def mark_article_as_posted(self, articles, article_hash):
        """Mark an article as posted to Telegram"""
        for article in articles:
            if article['hash'] == article_hash:
                article['posted_to_telegram'] = True
                article['posted_at'] = datetime.now().isoformat()
                break
    
    def run(self):
        """Main execution function - posts 1 article per run"""
        print("Starting article scraping and posting...")
        
        # Load existing articles
        existing_articles = self.load_existing_articles()
        existing_hashes = {article['hash'] for article in existing_articles}
        
        # Scrape new articles
        new_articles = self.scrape_articles()
        
        # Add only truly new articles (not already scraped)
        truly_new_articles = []
        if new_articles:
            for article in new_articles:
                if article['hash'] not in existing_hashes:
                    truly_new_articles.append(article)
        
        # Combine all articles (existing + new)
        all_articles = existing_articles + truly_new_articles
        
        if truly_new_articles:
            print(f"Found {len(truly_new_articles)} new articles")
        
        # Find next article to post
        article_to_post = self.get_next_article_to_post(all_articles)
        
        if article_to_post:
            # Send to Telegram
            if self.send_to_telegram(article_to_post):
                # Mark as posted
                self.mark_article_as_posted(all_articles, article_to_post['hash'])
                print(f"Posted article: {article_to_post['title'][:50]}...")
            else:
                print("Failed to send article to Telegram")
        else:
            print("No articles available to post")
        
        # Save updated articles (including new ones and posting status)
        if truly_new_articles or article_to_post:
            self.save_articles(all_articles)
            
        # Summary
        total_articles = len(all_articles)
        posted_articles = len([a for a in all_articles if a.get('posted_to_telegram', False)])
        print(f"Total articles: {total_articles}, Posted: {posted_articles}, Remaining: {total_articles - posted_articles}")

if __name__ == "__main__":
    scraper = BesederScraper()
    scraper.run()