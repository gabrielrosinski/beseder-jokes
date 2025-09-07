import os
import sys
import subprocess
from pathlib import Path

def create_batch_file():
    """Create a batch file to run the scraper"""
    script_dir = Path(__file__).parent.absolute()
    python_exe = sys.executable
    scraper_path = script_dir / "scraper.py"
    
    batch_content = f"""@echo off
cd /d "{script_dir}"
"{python_exe}" "{scraper_path}"
pause
"""
    
    batch_file = script_dir / "run_scraper.bat"
    with open(batch_file, 'w') as f:
        f.write(batch_content)
    
    print(f"Created batch file: {batch_file}")
    return batch_file

def setup_windows_task_scheduler():
    """Set up Windows Task Scheduler to run scraper every 12 hours"""
    try:
        script_dir = Path(__file__).parent.absolute()
        batch_file = create_batch_file()
        
        # Morning task (9:00 AM)
        task_name_morning = "BesederArticleScraperMorning"
        cmd_morning = [
            "schtasks", "/create",
            "/tn", task_name_morning,
            "/tr", str(batch_file),
            "/sc", "daily",
            "/st", "09:00",  # Run at 9:00 AM daily
            "/f"  # Force create (overwrite if exists)
        ]
        
        # Evening task (9:00 PM)
        task_name_evening = "BesederArticleScraperEvening"
        cmd_evening = [
            "schtasks", "/create",
            "/tn", task_name_evening,
            "/tr", str(batch_file),
            "/sc", "daily",
            "/st", "21:00",  # Run at 9:00 PM daily
            "/f"  # Force create (overwrite if exists)
        ]
        
        print("Creating scheduled tasks (every 12 hours)...")
        
        # Create morning task
        print(f"Creating morning task: {' '.join(cmd_morning)}")
        result_morning = subprocess.run(cmd_morning, capture_output=True, text=True)
        
        # Create evening task
        print(f"Creating evening task: {' '.join(cmd_evening)}")
        result_evening = subprocess.run(cmd_evening, capture_output=True, text=True)
        
        # Check results
        success_count = 0
        if result_morning.returncode == 0:
            print(f"✅ Successfully created morning task '{task_name_morning}'")
            success_count += 1
        else:
            print(f"❌ Error creating morning task:")
            print(f"   stdout: {result_morning.stdout}")
            print(f"   stderr: {result_morning.stderr}")
            
        if result_evening.returncode == 0:
            print(f"✅ Successfully created evening task '{task_name_evening}'")
            success_count += 1
        else:
            print(f"❌ Error creating evening task:")
            print(f"   stdout: {result_evening.stdout}")
            print(f"   stderr: {result_evening.stderr}")
        
        if success_count > 0:
            print(f"\n📅 Scheduler setup complete:")
            print(f"   - Runs every 12 hours (9:00 AM and 9:00 PM)")
            print(f"   - Posts 1 article per run")
            print(f"   - Executes: {batch_file}")
            print(f"\nTo manage tasks:")
            print(f"   - View: schtasks /query /tn {task_name_morning}")
            print(f"   - View: schtasks /query /tn {task_name_evening}")
            print(f"   - Delete: schtasks /delete /tn {task_name_morning} /f")
            print(f"   - Delete: schtasks /delete /tn {task_name_evening} /f")
            
    except Exception as e:
        print(f"❌ Error setting up scheduler: {e}")
        print("\nAlternative setup:")
        print("1. Open Task Scheduler (taskschd.msc)")
        print("2. Create Basic Task")
        print(f"3. Set to run: {batch_file}")
        print("4. Set trigger: Daily at 9:00 AM and 9:00 PM")

def main():
    """Main function to set up the scheduler"""
    print("Setting up Windows Task Scheduler for Beseder Article Scraper")
    print("=" * 60)
    
    # Check if running as administrator
    try:
        import ctypes
        is_admin = ctypes.windll.shell32.IsUserAnAdmin()
        if not is_admin:
            print("⚠️  Warning: Not running as administrator.")
            print("   Task creation might fail. Consider running as admin.")
            print()
    except:
        pass
    
    setup_windows_task_scheduler()

if __name__ == "__main__":
    main()