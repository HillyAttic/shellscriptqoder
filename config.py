"""
Configuration for Qoder Reset Tool
"""
import os
import sys

# Qoder specific configuration
QODER_CONFIG = {
    'app_name': 'Qoder',
    'machine_id_format': '1|{uuid}',  # Format for machine ID file
    'backup_suffix': '.backup.{timestamp}',  # Backup file suffix
    'required_files': [
        'machineid',
        'Local State',
        'Preferences'
    ]
}

def get_qoder_base_path():
    """Get the base path for Qoder based on the operating system"""
    if sys.platform == "win32":  # Windows
        appdata = os.getenv("APPDATA")
        if appdata:
            return os.path.join(appdata, "Qoder")
    elif sys.platform == "darwin":  # macOS
        return os.path.expanduser("~/Library/Application Support/Qoder")
    elif sys.platform == "linux":  # Linux
        return os.path.expanduser("~/.config/Qoder")
    
    return None

def get_qoder_file_paths():
    """Get all Qoder file paths"""
    base_path = get_qoder_base_path()
    if not base_path:
        return None
    
    return {
        'base_path': base_path,
        'machine_id': os.path.join(base_path, "machineid"),
        'local_state': os.path.join(base_path, "Local State"),
        'preferences': os.path.join(base_path, "Preferences")
    }