# Qoder Fresh Installation Reset Guide

## Understanding the Issue

As you've correctly identified, Qoder stores machine identifiers both locally and in the cloud:

### Local Storage Locations:
- Windows: `%APPDATA%\Qoder\machineid`
- macOS: `~/Library/Application Support/Qoder/machineid`
- Linux: `~/.config/Qoder/machineid`

### Cloud Storage:
Qoder synchronizes with Alibaba Cloud services:
- `cloudauth-device.aliyuncs.com`
- `device.saf.aliyuncs.com`
- Other Alibaba Cloud authentication endpoints

This means that simply resetting the local machine ID file is not sufficient if the cloud service still recognizes your device.

## Solution: Multi-Level Reset Approach

### Option 1: Standard Local Reset
This updates local files with new identifiers:
1. Generates new machine ID in the local file
2. Updates Local State and Preferences files
3. No backups are created (as requested)

### Option 2: Complete Local Reset
This removes all local Qoder data:
1. Deletes all contents of the Qoder directory
2. Forces Qoder to create fresh configuration on next launch
3. No backups are created (as requested)

### Option 3: Cloud-Aware Reset (Recommended)
This is the most thorough approach:
1. Performs complete local reset
2. Clears DNS cache and network connections
3. Provides instructions for additional steps

## Additional Steps for True Fresh Installation

After running the reset tool, you should also:

1. **Uninstall Qoder completely**
   - Use Windows "Add or Remove Programs"
   - Delete any remaining Qoder folders

2. **Clear Browser Data**
   - Clear cookies, cache, and local storage for any browser used with Qoder
   - Specifically clear data for `*.aliyuncs.com` domains

3. **Restart Your Computer**
   - This ensures all network connections are reset

4. **Change Network (if possible)**
   - Use a different IP address if possible
   - Connect through a different network or VPN

5. **Reinstall Qoder**
   - Download the latest version from official sources
   - Install as a completely fresh installation

## Running the Reset Tool

### From Command Line:
```bash
python reset_qoder_machine_id.py
```

### Using the Batch Script (Windows):
```bash
fresh_install_reset.bat
```

## Important Notes

- The cloud-aware reset is the most effective for completely starting fresh
- Qoder's cloud services may still recognize your device based on:
  - IP address
  - Browser fingerprint
  - Network characteristics
  - Account associations
- For maximum effectiveness, combine the reset with network changes
- **No backups are created** as per your request - all data is permanently deleted