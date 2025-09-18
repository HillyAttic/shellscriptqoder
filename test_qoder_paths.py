"""
Test script to verify Qoder paths exist
"""
import os
import sys
from reset_qoder_machine_id import get_qoder_paths

def test_qoder_paths():
    """Test if Qoder paths exist"""
    print("Testing Qoder paths...")
    
    paths = get_qoder_paths()
    if not paths:
        print("Error: Could not determine Qoder paths for this OS")
        return False
    
    print(f"Base path: {paths['base_path']}")
    
    # Check if base directory exists
    if not os.path.exists(paths['base_path']):
        print("Warning: Qoder base directory not found")
        print("Make sure Qoder is installed and has been run at least once")
        return False
    
    print("Qoder base directory found")
    
    # Check individual files
    files_to_check = [
        ('machine_id_path', 'machineid'),
        ('local_state_path', 'Local State'),
        ('preferences_path', 'Preferences')
    ]
    
    for path_key, file_name in files_to_check:
        file_path = paths[path_key]
        if os.path.exists(file_path):
            print(f"Found: {file_name}")
        else:
            print(f"Missing: {file_name}")
    
    return True

if __name__ == "__main__":
    test_qoder_paths()