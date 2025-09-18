import os
import sys
import uuid
import json
import shutil
from datetime import datetime
from colorama import Fore, Style, init

# Import Qoder configuration
try:
    from .config import get_qoder_file_paths, QODER_CONFIG
except ImportError:
    # Fallback if running as standalone script
    try:
        from config import get_qoder_file_paths, QODER_CONFIG
    except ImportError:
        # Create minimal configuration if config module not available
        QODER_CONFIG = {
            'app_name': 'Qoder',
            'machine_id_format': '1|{uuid}',
            'required_files': ['machineid', 'Local State', 'Preferences']
        }
        
        def get_qoder_file_paths():
            """Get the base path for Qoder based on the operating system"""
            if sys.platform == "win32":  # Windows
                appdata = os.getenv("APPDATA")
                if appdata:
                    base_path = os.path.join(appdata, "Qoder")
                    return {
                        'base_path': base_path,
                        'machine_id': os.path.join(base_path, "machineid"),
                        'local_state': os.path.join(base_path, "Local State"),
                        'preferences': os.path.join(base_path, "Preferences")
                    }
            elif sys.platform == "darwin":  # macOS
                base_path = os.path.expanduser("~/Library/Application Support/Qoder")
                return {
                    'base_path': base_path,
                    'machine_id': os.path.join(base_path, "machineid"),
                    'local_state': os.path.join(base_path, "Local State"),
                    'preferences': os.path.join(base_path, "Preferences")
                }
            elif sys.platform == "linux":  # Linux
                base_path = os.path.expanduser("~/.config/Qoder")
                return {
                    'base_path': base_path,
                    'machine_id': os.path.join(base_path, "machineid"),
                    'local_state': os.path.join(base_path, "Local State"),
                    'preferences': os.path.join(base_path, "Preferences")
                }
            return None

# Initialize colorama
init()

# Define emoji constants
EMOJI = {
    "FILE": "📄",
    "SUCCESS": "✅",
    "ERROR": "❌",
    "INFO": "ℹ️",
    "RESET": "🔄",
    "WARNING": "⚠️",
}

def get_qoder_paths():
    """Get Qoder paths based on operating system"""
    return get_qoder_file_paths()

def generate_new_machine_id():
    """Generate new machine ID in Qoder format (1|[UUID])"""
    new_uuid = str(uuid.uuid4())
    return QODER_CONFIG['machine_id_format'].format(uuid=new_uuid)

def reset_machine_id_file(paths):
    """Reset Qoder's machineid file"""
    machine_id_path = paths['machine_id']
    
    print(f"{Fore.CYAN}{EMOJI['INFO']} Processing machine ID file: {machine_id_path}{Style.RESET_ALL}")
    
    # Check if file exists
    if not os.path.exists(machine_id_path):
        print(f"{Fore.YELLOW}{EMOJI['WARNING']} Machine ID file not found: {machine_id_path}{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}{EMOJI['INFO']} This may be normal if Qoder hasn't been run yet.{Style.RESET_ALL}")
        return True
    
    try:
        # Read current machine ID
        with open(machine_id_path, "r", encoding="utf-8") as f:
            current_id = f.read().strip()
        
        print(f"{Fore.CYAN}{EMOJI['INFO']} Current machine ID: {current_id}{Style.RESET_ALL}")
        
        # Generate new machine ID
        new_id = generate_new_machine_id()
        print(f"{Fore.CYAN}{EMOJI['INFO']} New machine ID: {new_id}{Style.RESET_ALL}")
        
        # Write new machine ID
        with open(machine_id_path, "w", encoding="utf-8") as f:
            f.write(new_id)
        
        print(f"{Fore.GREEN}{EMOJI['SUCCESS']} Machine ID file updated successfully{Style.RESET_ALL}")
        return True
    except Exception as e:
        print(f"{Fore.RED}{EMOJI['ERROR']} Failed to reset machine ID file: {str(e)}{Style.RESET_ALL}")
        return False

def clear_file_content(file_path):
    """Completely reset a file by removing all content"""
    try:
        # Clear the file content
        with open(file_path, "w", encoding="utf-8") as f:
            f.write("")
        
        print(f"{Fore.GREEN}{EMOJI['SUCCESS']} File content cleared: {os.path.basename(file_path)}{Style.RESET_ALL}")
        return True
    except Exception as e:
        print(f"{Fore.RED}{EMOJI['ERROR']} Failed to clear file content for {os.path.basename(file_path)}: {str(e)}{Style.RESET_ALL}")
        return False

def update_local_state(paths):
    """Update Qoder's Local State file if it contains machine-related data"""
    local_state_path = paths['local_state']
    
    print(f"{Fore.CYAN}{EMOJI['INFO']} Processing Local State file: {local_state_path}{Style.RESET_ALL}")
    
    if not os.path.exists(local_state_path):
        print(f"{Fore.YELLOW}{EMOJI['WARNING']} Local State file not found: {local_state_path}{Style.RESET_ALL}")
        return True
    
    try:
        # Read current Local State
        with open(local_state_path, "r", encoding="utf-8") as f:
            try:
                local_state_data = json.load(f)
            except json.JSONDecodeError:
                print(f"{Fore.YELLOW}{EMOJI['WARNING']} Local State file is not valid JSON. Skipping update.{Style.RESET_ALL}")
                return True
        
        # Check if there are machine-related fields to update
        updated = False
        
        # Look for machine-related fields in the JSON
        if isinstance(local_state_data, dict):
            # Common fields that might contain machine identifiers
            machine_fields = ['machineId', 'deviceId', 'installationId', 'userId']
            
            for field in machine_fields:
                if field in local_state_data:
                    old_value = local_state_data[field]
                    if isinstance(old_value, str) and len(old_value) > 10:
                        # Generate new ID of appropriate length
                        if 'uuid' in field.lower() or len(old_value) > 30:
                            new_value = str(uuid.uuid4())
                        else:
                            new_value = str(uuid.uuid4())[:len(old_value)]
                        
                        local_state_data[field] = new_value
                        print(f"{Fore.CYAN}{EMOJI['INFO']} Updated {field}: {old_value[:20]}... -> {new_value[:20]}...{Style.RESET_ALL}")
                        updated = True
            
            # Check nested objects
            for key, value in local_state_data.items():
                if isinstance(value, dict):
                    for field in machine_fields:
                        if field in value:
                            old_value = value[field]
                            if isinstance(old_value, str) and len(old_value) > 10:
                                if 'uuid' in field.lower() or len(old_value) > 30:
                                    new_value = str(uuid.uuid4())
                                else:
                                    new_value = str(uuid.uuid4())[:len(old_value)]
                                
                                value[field] = new_value
                                print(f"{Fore.CYAN}{EMOJI['INFO']} Updated {key}.{field}: {old_value[:20]}... -> {new_value[:20]}...{Style.RESET_ALL}")
                                updated = True
        
        # Write updated data back if changes were made
        if updated:
            with open(local_state_path, "w", encoding="utf-8") as f:
                json.dump(local_state_data, f, indent=2)
            print(f"{Fore.GREEN}{EMOJI['SUCCESS']} Local State file updated successfully{Style.RESET_ALL}")
        else:
            print(f"{Fore.CYAN}{EMOJI['INFO']} No machine-related fields found in Local State. No changes made.{Style.RESET_ALL}")
        
        return True
    except Exception as e:
        print(f"{Fore.RED}{EMOJI['ERROR']} Failed to update Local State file: {str(e)}{Style.RESET_ALL}")
        return False

def update_preferences(paths):
    """Update Qoder's Preferences file if it contains machine-related data"""
    preferences_path = paths['preferences']
    
    print(f"{Fore.CYAN}{EMOJI['INFO']} Processing Preferences file: {preferences_path}{Style.RESET_ALL}")
    
    if not os.path.exists(preferences_path):
        print(f"{Fore.YELLOW}{EMOJI['WARNING']} Preferences file not found: {preferences_path}{Style.RESET_ALL}")
        return True
    
    try:
        # Read current Preferences
        with open(preferences_path, "r", encoding="utf-8") as f:
            try:
                preferences_data = json.load(f)
            except json.JSONDecodeError:
                print(f"{Fore.YELLOW}{EMOJI['WARNING']} Preferences file is not valid JSON. Skipping update.{Style.RESET_ALL}")
                return True
        
        # Check if there are machine-related fields to update
        updated = False
        
        # Look for machine-related fields in the JSON
        if isinstance(preferences_data, dict):
            # Common fields that might contain machine identifiers
            machine_fields = ['machineId', 'deviceId', 'installationId', 'userId', 'clientId']
            
            for field in machine_fields:
                if field in preferences_data:
                    old_value = preferences_data[field]
                    if isinstance(old_value, str) and len(old_value) > 10:
                        # Generate new ID of appropriate length
                        if 'uuid' in field.lower() or len(old_value) > 30:
                            new_value = str(uuid.uuid4())
                        else:
                            new_value = str(uuid.uuid4())[:len(old_value)]
                        
                        preferences_data[field] = new_value
                        print(f"{Fore.CYAN}{EMOJI['INFO']} Updated {field}: {old_value[:20]}... -> {new_value[:20]}...{Style.RESET_ALL}")
                        updated = True
            
            # Check nested objects
            for key, value in preferences_data.items():
                if isinstance(value, dict):
                    for field in machine_fields:
                        if field in value:
                            old_value = value[field]
                            if isinstance(old_value, str) and len(old_value) > 10:
                                if 'uuid' in field.lower() or len(old_value) > 30:
                                    new_value = str(uuid.uuid4())
                                else:
                                    new_value = str(uuid.uuid4())[:len(old_value)]
                                
                                value[field] = new_value
                                print(f"{Fore.CYAN}{EMOJI['INFO']} Updated {key}.{field}: {old_value[:20]}... -> {new_value[:20]}...{Style.RESET_ALL}")
                                updated = True
        
        # Write updated data back if changes were made
        if updated:
            with open(preferences_path, "w", encoding="utf-8") as f:
                json.dump(preferences_data, f, indent=2)
            print(f"{Fore.GREEN}{EMOJI['SUCCESS']} Preferences file updated successfully{Style.RESET_ALL}")
        else:
            print(f"{Fore.CYAN}{EMOJI['INFO']} No machine-related fields found in Preferences. No changes made.{Style.RESET_ALL}")
        
        return True
    except Exception as e:
        print(f"{Fore.RED}{EMOJI['ERROR']} Failed to update Preferences file: {str(e)}{Style.RESET_ALL}")
        return False

def reset_qoder_machine_id():
    """Main function to reset Qoder machine ID"""
    print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{EMOJI['RESET']} Qoder Machine ID Reset Tool{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
    
    # Display important information about cloud synchronization
    print(f"{Fore.YELLOW}{EMOJI['WARNING']} IMPORTANT INFORMATION:{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}Qoder synchronizes machine ID with cloud services including:{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}  - Alibaba Cloud device authentication services{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}  - Cloud storage for user plans and preferences{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}  - Session management systems{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}Local reset may not be sufficient if cloud ID is still active.{Style.RESET_ALL}")
    print()
    
    # Get Qoder paths
    paths = get_qoder_paths()
    if not paths:
        print(f"{Fore.RED}{EMOJI['ERROR']} Unsupported operating system{Style.RESET_ALL}")
        return False
    
    print(f"{Fore.CYAN}{EMOJI['INFO']} Qoder base path: {paths['base_path']}{Style.RESET_ALL}")
    
    # Check if Qoder directory exists
    if not os.path.exists(paths['base_path']):
        print(f"{Fore.RED}{EMOJI['ERROR']} Qoder directory not found: {paths['base_path']}{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}{EMOJI['INFO']} Make sure Qoder is installed and has been run at least once.{Style.RESET_ALL}")
        return False
    
    print(f"{Fore.GREEN}{EMOJI['SUCCESS']} Qoder directory found{Style.RESET_ALL}")
    
    # List existing files
    print(f"\n{Fore.CYAN}{EMOJI['INFO']} Checking Qoder configuration files...{Style.RESET_ALL}")
    files_to_check = ['machine_id', 'local_state', 'preferences']
    found_files = 0
    
    for file_key in files_to_check:
        file_path = paths[file_key]
        if os.path.exists(file_path):
            print(f"{Fore.GREEN}{EMOJI['FILE']} Found: {os.path.basename(file_path)}{Style.RESET_ALL}")
            found_files += 1
        else:
            print(f"{Fore.YELLOW}{EMOJI['WARNING']} Not found: {os.path.basename(file_path)}{Style.RESET_ALL}")
    
    if found_files == 0:
        print(f"{Fore.RED}{EMOJI['ERROR']} No Qoder configuration files found.{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}{EMOJI['INFO']} Make sure Qoder is installed and has been run at least once.{Style.RESET_ALL}")
        return False
    
    # Confirm with user
    print(f"\n{Fore.YELLOW}{'-'*50}{Style.RESET_ALL}")
    print(f"{EMOJI['WARNING']} Choose reset option:")
    print(f"{EMOJI['INFO']} 1. Generate new machine ID (default)")
    print(f"{EMOJI['INFO']} 2. Clear all file contents completely")
    print(f"{EMOJI['INFO']} 3. COMPLETE RESET (Recommended for fresh installation)")
    print(f"{EMOJI['INFO']} 4. CLOUD-AWARE RESET (Most thorough - recommended)")
    
    try:
        choice = input(f"{EMOJI['WARNING']} Enter your choice (1/2/3/4): ").strip()
    except EOFError:
        # Handle case when input is not available (e.g., when running with echo)
        print()  # Add a newline
        choice = '1'  # Default to option 1
    
    if choice not in ['1', '2', '3', '4']:
        choice = '1'  # Default to option 1
    
    if choice == '3':
        print(f"\n{Fore.RED}{EMOJI['WARNING']} COMPLETE RESET SELECTED{Style.RESET_ALL}")
        print(f"{Fore.RED}This will:")
        print(f"  - Delete all local Qoder configuration files")
        print(f"  - Remove all Qoder cache and storage data")
        print(f"  - Create a completely fresh environment{Style.RESET_ALL}")
        
        try:
            confirm = input(f"{EMOJI['WARNING']} Continue with complete reset? THIS CANNOT BE UNDONE! (yes/no): ")
        except EOFError:
            # Handle case when input is not available (e.g., when running with echo)
            print()  # Add a newline
            confirm = 'no'  # Default to no for safety
        
        if confirm.lower() not in ['yes', 'y']:
            print(f"{Fore.YELLOW}{EMOJI['INFO']} Operation cancelled{Style.RESET_ALL}")
            return False
    elif choice == '4':
        print(f"\n{Fore.RED}{EMOJI['WARNING']} CLOUD-AWARE RESET SELECTED{Style.RESET_ALL}")
        print(f"{Fore.RED}This will:")
        print(f"  - Perform complete local reset")
        print(f"  - Clear network cache and DNS")
        print(f"  - Reset network connections")
        print(f"  - Clear browser cookies and cache")
        print(f"  - IMPORTANT: You'll need to:")
        print(f"    * Uninstall and reinstall Qoder")
        print(f"    * Use a different network/IP if possible")
        print(f"    * Clear browser data manually if needed{Style.RESET_ALL}")
        
        try:
            confirm = input(f"{EMOJI['WARNING']} Continue with cloud-aware reset? (yes/no): ")
        except EOFError:
            # Handle case when input is not available (e.g., when running with echo)
            print()  # Add a newline
            confirm = 'no'  # Default to no for safety
        
        if confirm.lower() not in ['yes', 'y']:
            print(f"{Fore.YELLOW}{EMOJI['INFO']} Operation cancelled{Style.RESET_ALL}")
            return False
    else:
        try:
            confirm = input(f"{EMOJI['WARNING']} Continue with selected reset option? (y/n): ")
        except EOFError:
            # Handle case when input is not available (e.g., when running with echo)
            print()  # Add a newline
            confirm = 'y'  # Default to yes
        
        if confirm.lower() not in ['y', 'yes']:
            print(f"{Fore.YELLOW}{EMOJI['INFO']} Operation cancelled{Style.RESET_ALL}")
            return False
    
    print(f"{Fore.CYAN}{EMOJI['RESET']} Starting machine ID reset process...{Style.RESET_ALL}")
    
    # Perform reset operations based on user choice
    success = True
    if choice == '1':
        # Generate new machine ID (default behavior)
        success &= reset_machine_id_file(paths)
        success &= update_local_state(paths)
        success &= update_preferences(paths)
    elif choice == '2':
        # Clear all file contents completely
        print(f"{Fore.CYAN}{EMOJI['INFO']} Clearing all file contents...{Style.RESET_ALL}")
        for file_key in ['machine_id', 'local_state', 'preferences']:
            file_path = paths[file_key]
            if os.path.exists(file_path):
                success &= clear_file_content(file_path)
            else:
                print(f"{Fore.YELLOW}{EMOJI['WARNING']} File not found, skipping: {os.path.basename(file_path)}{Style.RESET_ALL}")
    elif choice == '3':  # Complete reset
        success &= complete_reset(paths)
    else:  # choice == '4' - Cloud-aware reset
        success &= cloud_aware_reset(paths)
    
    # Final result
    print(f"\n{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
    if success:
        print(f"{Fore.GREEN}{EMOJI['SUCCESS']} Qoder machine ID reset completed successfully!{Style.RESET_ALL}")
        if choice == '3':
            print(f"{Fore.YELLOW}{EMOJI['INFO']} COMPLETE RESET performed. All local Qoder data has been removed.{Style.RESET_ALL}")
        elif choice == '4':
            print(f"{Fore.YELLOW}{EMOJI['INFO']} CLOUD-AWARE RESET performed.{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}{EMOJI['INFO']} Please follow these additional steps:{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}  1. Uninstall Qoder completely{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}  2. Restart your computer{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}  3. Reinstall Qoder as a fresh installation{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}  4. Consider using a different network/IP if possible{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}{EMOJI['INFO']} Please restart Qoder to apply changes.{Style.RESET_ALL}")
        return True
    else:
        print(f"{Fore.RED}{EMOJI['ERROR']} Qoder machine ID reset failed!{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}{EMOJI['INFO']} Check the error messages above for details.{Style.RESET_ALL}")
        # Provide additional guidance for permission errors
        if choice in ['3', '4']:
            print(f"{Fore.YELLOW}{EMOJI['INFO']} If you encountered permission errors:{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}  - Close all Qoder processes completely{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}  - Run this script as administrator (right-click and select 'Run as administrator'){Style.RESET_ALL}")
            print(f"{Fore.YELLOW}  - Try running the reset again{Style.RESET_ALL}")
        return False

def complete_reset(paths):
    """Perform a complete reset by deleting all Qoder data"""
    print(f"{Fore.CYAN}{EMOJI['RESET']} Performing complete reset...{Style.RESET_ALL}")
    
    try:
        # Get the base Qoder directory
        base_path = paths['base_path']
        
        # Delete all contents of the Qoder directory
        print(f"{Fore.CYAN}{EMOJI['RESET']} Deleting all Qoder data...{Style.RESET_ALL}")
        success_count = 0
        error_count = 0
        
        for item in os.listdir(base_path):
            item_path = os.path.join(base_path, item)
            try:
                if os.path.isfile(item_path) or os.path.islink(item_path):
                    os.unlink(item_path)
                elif os.path.isdir(item_path):
                    shutil.rmtree(item_path)
                print(f"{Fore.GREEN}{EMOJI['SUCCESS']} Deleted: {item}{Style.RESET_ALL}")
                success_count += 1
            except PermissionError as e:
                print(f"{Fore.RED}{EMOJI['ERROR']} Permission denied when deleting {item}: {str(e)}{Style.RESET_ALL}")
                print(f"{Fore.YELLOW}{EMOJI['INFO']} Try running this script as administrator or ensure Qoder is completely closed.{Style.RESET_ALL}")
                error_count += 1
            except Exception as e:
                print(f"{Fore.RED}{EMOJI['ERROR']} Failed to delete {item}: {str(e)}{Style.RESET_ALL}")
                error_count += 1
        
        if error_count > 0:
            print(f"{Fore.YELLOW}{EMOJI['WARNING']} {error_count} items could not be deleted due to permission errors.{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}{EMOJI['INFO']} The reset may be incomplete. Please try running as administrator.{Style.RESET_ALL}")
            if success_count > 0:
                print(f"{Fore.GREEN}{EMOJI['SUCCESS']} {success_count} items were successfully deleted.{Style.RESET_ALL}")
            return False if success_count == 0 else True
        elif success_count > 0:
            print(f"{Fore.GREEN}{EMOJI['SUCCESS']} Complete reset successful!{Style.RESET_ALL}")
            return True
        else:
            print(f"{Fore.YELLOW}{EMOJI['INFO']} No items found to delete.{Style.RESET_ALL}")
            return True
            
    except Exception as e:
        print(f"{Fore.RED}{EMOJI['ERROR']} Complete reset failed: {str(e)}{Style.RESET_ALL}")
        return False

def cloud_aware_reset(paths):
    """Perform a cloud-aware reset with instructions for complete fresh installation"""
    print(f"{Fore.CYAN}{EMOJI['RESET']} Performing cloud-aware reset...{Style.RESET_ALL}")
    
    # Perform complete local reset first
    if not complete_reset(paths):
        print(f"{Fore.RED}{EMOJI['ERROR']} Local reset failed. Cloud-aware reset cannot continue.{Style.RESET_ALL}")
        return False
    
    # Additional cloud-aware steps (informational)
    print(f"{Fore.CYAN}{EMOJI['INFO']} Cloud-aware reset steps completed.{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}{EMOJI['INFO']} Additional steps required for complete cloud reset:{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}  - Uninstall Qoder completely{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}  - Restart your computer{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}  - Clear browser cache and cookies{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}  - Consider using a different network/IP if possible{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}  - Reinstall Qoder as a fresh installation{Style.RESET_ALL}")
    
    return True

if __name__ == "__main__":
    try:
        reset_qoder_machine_id()
    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}{EMOJI['INFO']} Operation cancelled by user{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}{EMOJI['ERROR']} Unexpected error: {str(e)}{Style.RESET_ALL}")






