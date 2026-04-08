#!/usr/bin/env python3
"""
Requirements checker script
Verifies that all necessary tools are installed before setup
"""

import sys
import subprocess
import platform

def check_python():
    """Check Python version"""
    version = sys.version_info
    if version.major >= 3 and version.minor >= 9:
        print(f"✓ Python {version.major}.{version.minor}.{version.micro} - OK")
        return True
    else:
        print(f"✗ Python {version.major}.{version.minor}.{version.micro} - Need 3.9+")
        return False

def check_command(command, name, version_flag="--version"):
    """Check if a command exists and get version"""
    try:
        result = subprocess.run(
            [command, version_flag],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.returncode == 0:
            version = result.stdout.split('\n')[0]
            print(f"✓ {name} - {version}")
            return True
    except (subprocess.TimeoutExpired, FileNotFoundError):
        pass
    
    print(f"✗ {name} - Not found")
    return False

def check_mysql():
    """Check MySQL installation"""
    commands = [
        ("mysql", "--version"),
        ("mysqld", "--version")
    ]
    
    for cmd, flag in commands:
        try:
            result = subprocess.run(
                [cmd, flag],
                capture_output=True,
                text=True,
                timeout=5
            )
            if result.returncode == 0:
                version = result.stdout.split('\n')[0]
                print(f"✓ MySQL - {version}")
                return True
        except (subprocess.TimeoutExpired, FileNotFoundError):
            continue
    
    print("✗ MySQL - Not found")
    return False

def main():
    print("=" * 60)
    print("Checking System Requirements")
    print("=" * 60)
    print()
    
    print(f"Operating System: {platform.system()} {platform.release()}")
    print()
    
    results = []
    
    # Check Python
    results.append(("Python 3.9+", check_python()))
    
    # Check Node.js
    results.append(("Node.js", check_command("node", "Node.js", "-v")))
    
    # Check npm
    results.append(("npm", check_command("npm", "npm", "-v")))
    
    # Check MySQL
    results.append(("MySQL", check_mysql()))
    
    # Check pip
    results.append(("pip", check_command("pip", "pip", "--version")))
    
    print()
    print("=" * 60)
    print("Summary")
    print("=" * 60)
    
    all_ok = all(result[1] for result in results)
    
    if all_ok:
        print("✓ All requirements met! You can proceed with setup.")
        print()
        print("Next steps:")
        print("1. Create MySQL database: task_knowledge_db")
        print("2. cd backend && python -m venv venv")
        print("3. Activate venv and run: pip install -r requirements.txt")
        print("4. Configure .env file")
        print("5. cd frontend && npm install")
        print("6. Start backend: uvicorn app.main:app --reload")
        print("7. Start frontend: npm start")
    else:
        print("✗ Some requirements are missing. Please install:")
        for name, ok in results:
            if not ok:
                print(f"  - {name}")
        print()
        print("Installation guides:")
        print("- Python: https://www.python.org/downloads/")
        print("- Node.js: https://nodejs.org/")
        print("- MySQL: https://dev.mysql.com/downloads/")
    
    print()
    return 0 if all_ok else 1

if __name__ == "__main__":
    sys.exit(main())
