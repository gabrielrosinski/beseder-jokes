import subprocess
import os

def handler(event, context):
    # Construct absolute path to scraper.py
    scraper_path = os.path.join(os.path.dirname(__file__), "..", "..", "scraper.py")

    # Run scraper.py
    result = subprocess.run(
        ["python3", scraper_path],
        capture_output=True,
        text=True
    )

    return {
        "statusCode": 200,
        "body": f"Scheduler ran scraper.py:\n{result.stdout}\nErrors:\n{result.stderr}"
    }
