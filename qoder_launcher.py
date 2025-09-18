"""
Launcher script to integrate Qoder reset into Cursor Free VIP menu
"""
import sys
import os

# Add the parent directory to the Python path so we can import the main module
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def run_qoder_reset(translator=None):
    """Run the Qoder machine ID reset tool"""
    try:
        # Import the main reset function
        from qoder_reset.reset_qoder_machine_id import reset_qoder_machine_id
        
        # Run the reset function
        reset_qoder_machine_id()
        
        # Wait for user input before returning to menu
        input("\nPress Enter to return to the main menu...")
        
    except ImportError as e:
        print(f"Error importing Qoder reset module: {e}")
        input("\nPress Enter to return to the main menu...")
    except Exception as e:
        print(f"Error running Qoder reset: {e}")
        input("\nPress Enter to return to the main menu...")

def show_reset_info(translator=None):
    """Show information about Qoder reset options"""
    print("\nQoder Reset Options:")
    print("1. Standard Reset - Updates local machine ID files")
    print("2. Complete Reset - Removes all local Qoder data")
    print("3. Cloud-Aware Reset - Most thorough reset with network clearing")
    print("\nFor a truly fresh installation, we recommend the Cloud-Aware Reset.")
    print("This addresses both local and cloud-based machine identification.")
    input("\nPress Enter to continue...")

if __name__ == "__main__":
    run_qoder_reset()