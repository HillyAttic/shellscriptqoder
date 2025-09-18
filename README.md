# Qoder Machine ID Reset Tool

This tool is designed to reset the machine ID for Qoder IDE, similar to how the Cursor Free VIP project works for Cursor IDE.

## Features

- Resets Qoder's machine ID file ([machineid](file:///C:/Users/LENOVO/AppData/Roaming/Qoder/machineid))
- Updates related configuration files (Local State, Preferences)
- Creates backups of all files before modification
- Cross-platform support (Windows, macOS, Linux)
- User-friendly interface with clear status messages
- Error handling and recovery

## How It Works

Qoder stores its machine identification in the following locations:

### Windows
```
%APPDATA%\Qoder\machineid
%APPDATA%\Qoder\Local State
%APPDATA%\Qoder\Preferences
```

### macOS
```
~/Library/Application Support/Qoder/machineid
~/Library/Application Support/Qoder/Local State
~/Library/Application Support/Qoder/Preferences
```

### Linux
```
~/.config/Qoder/machineid
~/.config/Qoder/Local State
~/.config/Qoder/Preferences
```

The main machine ID file contains a UUID in the format: `1|[UUID]`

## Usage

### Method 1: Using the Batch File (Windows)
1. Make sure Qoder is closed
2. Double-click `reset_qoder.bat`
3. Follow the prompts

### Method 2: Using Python Directly
1. Make sure Qoder is closed
2. Run from command line:
   ```bash
   python reset_qoder_machine_id.py
   ```
3. Follow the prompts

### Method 3: Integration with Cursor Free VIP
To integrate this with the main Cursor Free VIP project:

1. Copy the `reset_qoder_machine_id.py` file to the main project directory
2. Modify `main.py` to add the Qoder reset option to the menu

## Requirements

- Python 3.6 or higher
- colorama package (usually included in Cursor Free VIP dependencies)

## Warning

- This tool modifies Qoder's configuration files
- Always close Qoder before running this tool
- Backups are automatically created, but use at your own risk
- This is for educational purposes only

## Troubleshooting

If you encounter any issues:

1. Make sure Qoder is completely closed
2. Run the tool as administrator (Windows) or with sudo (Linux/macOS) if needed
3. Check that Qoder has been run at least once to create the configuration files
4. Verify the paths exist and are accessible

### Windows Permission Issues

On Windows, you may encounter permission errors when trying to delete certain files. This is common with cache files that are locked by the system.

**Solution**: 
- Close all Qoder processes completely
- Run the reset tool as administrator (right-click and select "Run as administrator")
- See [README_PERMISSIONS.md](file:///C:/Users/LENOVO/Downloads/Compressed/cursor-free-vip-main/cursor-free-vip-main/qoder_reset/README_PERMISSIONS.md) for detailed instructions on resolving permission issues