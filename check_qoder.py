"""
Utility script to check if Qoder is installed and accessible
"""
import os
import sys
from reset_qoder_machine_id import get_qoder_paths

def check_qoder_installation():
    """Check if Qoder is installed and accessible"""
    print("Checking Qoder installation...")
    
    # Get Qoder paths
    paths = get_qoder_paths()
    if not paths:
        print("❌ Could not determine Qoder paths for this operating system")
        return False
    
    print(f"ℹ️ Qoder base directory: {paths['base_path']}")
    
    # Check if base directory exists
    if not os.path.exists(paths['base_path']):
        print("❌ Qoder is not installed or has never been run")
        print("   Please install Qoder and run it at least once before using this tool")
        return False
    
    print("✅ Qoder directory found")
    
    # Check required files
    required_files = ['machine_id', 'local_state', 'preferences']
    found_files = []
    missing_files = []
    
    for file_key in required_files:
        file_path = paths[file_key]
        if os.path.exists(file_path):
            found_files.append(file_key)
            print(f"✅ Found: {os.path.basename(file_path)}")
        else:
            missing_files.append(file_key)
            print(f"❌ Missing: {os.path.basename(file_path)}")
    
    if missing_files:
        print(f"⚠️ Some Qoder configuration files are missing")
        print("   This may be normal if Qoder hasn't been fully initialized")
    
    return len(found_files) > 0

if __name__ == "__main__":
    check_qoder_installation()