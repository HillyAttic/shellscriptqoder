# Qoder Reset Tool - Permission Issues Guide

## Common Permission Errors on Windows

When running the Qoder reset tool on Windows, you may encounter permission errors like:

```
[WinError 5] Access is denied
[WinError 32] The process cannot access the file because it is being used by another process
```

## Solutions

### 1. Ensure Qoder is Completely Closed

Before running the reset tool:

1. Close Qoder completely (check system tray for any running processes)
2. Wait a few seconds for all processes to terminate
3. Optionally, check Task Manager to ensure no Qoder processes are running

### 2. Run as Administrator

Right-click on the batch file or Python script and select "Run as administrator":

- For normal reset: Right-click `reset_qoder.bat` → "Run as administrator"
- For fresh install reset: Right-click `fresh_install_reset.bat` → "Run as administrator"
- For direct Python execution: Right-click `reset_qoder_machine_id.py` → "Run as administrator"

### 3. Alternative Method: Command Line with Admin Rights

1. Open Command Prompt as Administrator:
   - Press Win + X
   - Select "Command Prompt (Admin)" or "Windows PowerShell (Admin)"
2. Navigate to the script directory:
   ```cmd
   cd "C:\path\to\qoder_reset"
   ```
3. Run the script:
   ```cmd
   python reset_qoder_machine_id.py
   ```

## Why These Errors Occur

1. **File Locking**: Windows locks files that are currently in use by running processes
2. **Insufficient Permissions**: Some system directories require elevated privileges to modify
3. **Background Processes**: Qoder may have background services or processes still running

## Best Practices

1. Always close Qoder completely before running the reset tool
2. Run the reset tool as administrator for complete reset options
3. If errors persist, restart your computer and try again
4. For cloud-aware reset, follow all post-reset instructions carefully

## Need More Help?

If you continue to experience issues:

1. Check that no Qoder processes are running in Task Manager
2. Temporarily disable antivirus software that might be locking files
3. Ensure you have write permissions to the Qoder configuration directory
4. Consider manually deleting the Qoder configuration folder as administrator