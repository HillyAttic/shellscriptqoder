# Integration Guide: Qoder Reset with Cursor Free VIP

This guide explains how to integrate the Qoder Machine ID Reset functionality with the main Cursor Free VIP project.

## Directory Structure

The Qoder reset functionality is contained in a separate directory:
```
cursor-free-vip-main/
├── qoder_reset/
│   ├── reset_qoder_machine_id.py  (Main reset script)
│   ├── qoder_launcher.py          (Integration launcher)
│   ├── config.py                  (Configuration)
│   ├── check_qoder.py             (Installation checker)
│   ├── test_qoder_paths.py        (Path tester)
│   ├── reset_qoder.bat            (Windows batch file)
│   ├── README.md                  (Documentation)
│   ├── INTEGRATION.md             (This file)
│   └── requirements.txt           (Dependencies)
└── main.py                       (Main Cursor Free VIP script)
```

## Integration Steps

### 1. Menu Integration

The menu has already been updated in [main.py](file://c:\Users\LENOVO\Downloads\Compressed\cursor-free-vip-main\cursor-free-vip-main\main.py) to include the Qoder reset option:
- Option 18: "Reset Qoder Machine ID"

### 2. Menu Handling

The menu handling logic in [main.py](file://c:\Users\LENOVO\Downloads\Compressed\cursor-free-vip-main\cursor-free-vip-main\main.py) has been updated to handle option "18" by calling the Qoder launcher.

### 3. Launcher Script

The [qoder_launcher.py](file://c:\Users\LENOVO\Downloads\Compressed\cursor-free-vip-main\cursor-free-vip-main\qoder_reset\qoder_launcher.py) script serves as a bridge between the main menu and the Qoder reset functionality:
- It imports and runs the Qoder reset function
- It handles any import errors gracefully
- It returns to the main menu after completion

## Standalone Usage

The Qoder reset tool can also be used standalone:

### Windows
1. Double-click `reset_qoder.bat`
2. Or run from command line: `python reset_qoder_machine_id.py`

### macOS/Linux
1. Run from command line: `python3 reset_qoder_machine_id.py`

## Dependencies

The Qoder reset tool requires:
- Python 3.6+
- colorama (included in Cursor Free VIP dependencies)

## Configuration

The Qoder reset tool uses the same configuration approach as the main Cursor Free VIP project:
- Automatically detects Qoder installation paths based on OS
- Uses the same colorama styling for consistent UI
- Follows the same error handling patterns

## Testing

To test the integration:
1. Run the main Cursor Free VIP application
2. Select option 18 from the menu
3. The Qoder reset tool should run and return to the main menu

## Troubleshooting

If the integration doesn't work:
1. Ensure the qoder_reset directory is in the same directory as [main.py](file://c:\Users\LENOVO\Downloads\Compressed\cursor-free-vip-main\cursor-free-vip-main\main.py)
2. Check that Python can import modules from the qoder_reset package
3. Verify that the menu option numbers are correct in both places