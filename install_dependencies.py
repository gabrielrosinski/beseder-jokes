import subprocess
import sys
import os
import urllib.request
from pathlib import Path

class DependencyInstaller:
    def __init__(self):
        self.script_dir = Path(__file__).parent.absolute()
        self.requirements_file = self.script_dir / "requirements.txt"
        
    def check_python_installation(self):
        """Check if Python is installed and accessible"""
        try:
            result = subprocess.run([sys.executable, "--version"], 
                                  capture_output=True, text=True)
            if result.returncode == 0:
                python_version = result.stdout.strip()
                print(f"[OK] Python found: {python_version}")
                return True
            else:
                print("[ERROR] Python not found")
                return False
        except Exception as e:
            print(f"[ERROR] Error checking Python: {e}")
            return False
    
    def check_pip_installation(self):
        """Check if pip is installed"""
        try:
            result = subprocess.run([sys.executable, "-m", "pip", "--version"], 
                                  capture_output=True, text=True)
            if result.returncode == 0:
                pip_version = result.stdout.strip()
                print(f"[OK] Pip found: {pip_version}")
                return True
            else:
                print("[ERROR] Pip not found")
                return False
        except Exception as e:
            print(f"[ERROR] Error checking pip: {e}")
            return False
    
    def install_pip(self):
        """Install pip if not present"""
        print("Installing pip...")
        try:
            # Download get-pip.py
            get_pip_url = "https://bootstrap.pypa.io/get-pip.py"
            get_pip_path = self.script_dir / "get-pip.py"
            
            print("Downloading get-pip.py...")
            urllib.request.urlretrieve(get_pip_url, get_pip_path)
            
            # Run get-pip.py
            result = subprocess.run([sys.executable, str(get_pip_path)], 
                                  capture_output=True, text=True)
            
            if result.returncode == 0:
                print("[OK] Pip installed successfully")
                # Clean up
                get_pip_path.unlink()
                return True
            else:
                print(f"[ERROR] Failed to install pip: {result.stderr}")
                return False
                
        except Exception as e:
            print(f"[ERROR] Error installing pip: {e}")
            return False
    
    def upgrade_pip(self):
        """Upgrade pip to latest version"""
        print("Upgrading pip to latest version...")
        try:
            result = subprocess.run([
                sys.executable, "-m", "pip", "install", "--upgrade", "pip"
            ], capture_output=True, text=True)
            
            if result.returncode == 0:
                print("[OK] Pip upgraded successfully")
                return True
            else:
                print(f"⚠️  Pip upgrade warning: {result.stderr}")
                return True  # Still continue even if upgrade fails
                
        except Exception as e:
            print(f"⚠️  Error upgrading pip: {e}")
            return True  # Still continue
    
    def install_requirements(self):
        """Install requirements from requirements.txt"""
        if not self.requirements_file.exists():
            print(f"[ERROR] Requirements file not found: {self.requirements_file}")
            return False
        
        print(f"Installing dependencies from {self.requirements_file}")
        
        try:
            # Try regular install first
            result = subprocess.run([
                sys.executable, "-m", "pip", "install", "-r", str(self.requirements_file)
            ], capture_output=True, text=True)
            
            if result.returncode == 0:
                print("[OK] All dependencies installed successfully")
                print(result.stdout)
                return True
            else:
                print("[ERROR] Failed to install with regular pip, trying with --user flag...")
                
                # Try with --user flag
                result = subprocess.run([
                    sys.executable, "-m", "pip", "install", "--user", 
                    "-r", str(self.requirements_file)
                ], capture_output=True, text=True)
                
                if result.returncode == 0:
                    print("[OK] Dependencies installed with --user flag")
                    print(result.stdout)
                    return True
                else:
                    print(f"[ERROR] Failed to install dependencies: {result.stderr}")
                    return False
                    
        except Exception as e:
            print(f"[ERROR] Error installing dependencies: {e}")
            return False
    
    def test_imports(self):
        """Test if all required packages can be imported"""
        required_packages = [
            ('requests', 'requests'),
            ('bs4', 'beautifulsoup4'),
            ('dotenv', 'python-dotenv')
        ]
        
        print("\nTesting package imports...")
        all_good = True
        
        for import_name, package_name in required_packages:
            try:
                __import__(import_name)
                print(f"[OK] {package_name} - OK")
            except ImportError:
                print(f"[ERROR] {package_name} - FAILED")
                all_good = False
        
        return all_good
    
    def run_installation(self):
        """Run the complete installation process"""
        print("=" * 60)
        print("Beseder Article Scraper - Dependency Installer")
        print("=" * 60)
        
        # Check Python
        if not self.check_python_installation():
            print("\n[ERROR] INSTALLATION FAILED")
            print("Please install Python from https://python.org/downloads/")
            print("Make sure to check 'Add Python to PATH' during installation")
            return False
        
        # Check/Install pip
        if not self.check_pip_installation():
            if not self.install_pip():
                print("\n[ERROR] INSTALLATION FAILED - Could not install pip")
                return False
        
        # Upgrade pip
        self.upgrade_pip()
        
        # Install requirements
        if not self.install_requirements():
            print("\n[ERROR] INSTALLATION FAILED - Could not install dependencies")
            print("\nManual installation:")
            print("Try running these commands manually:")
            print(f"  pip install -r {self.requirements_file}")
            print("  pip install --user -r requirements.txt")
            return False
        
        # Test imports
        if not self.test_imports():
            print("\n⚠️  INSTALLATION WARNING - Some packages may not be working")
            print("Try running the scraper to see if it works anyway")
            return False
        
        print("\n" + "=" * 60)
        print("[OK] INSTALLATION COMPLETED SUCCESSFULLY!")
        print("=" * 60)
        print("You can now run:")
        print("  python scraper.py")
        print("  python setup_scheduler.py")
        return True

def main():
    installer = DependencyInstaller()
    success = installer.run_installation()
    
    if not success:
        input("\nPress Enter to exit...")
        sys.exit(1)
    else:
        input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()