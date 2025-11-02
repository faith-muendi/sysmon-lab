# Install & Usage Guide

## On Kali (analysis machine)
1. Download the ZIP and extract:
   ```bash
   cd ~/Downloads
   unzip sysmon_lab_package.zip -d Sysmon_Lab
   cd Sysmon_Lab
   ```
2. Run the parser against the sample:
   ```bash
   python3 sysmon_parser.py sample_sysmon_events.csv
   ```
3. When you get a real Sysmon export (CSV), copy it into this folder and rerun:
   ```bash
   python3 sysmon_parser.py path/to/sysmon_events.csv --out filtered.csv --top 10
   ```

## On Windows (VM where Sysmon will run)
1. Copy `sysmon-config.xml` to `C:\Sysmon` (create folder if needed).
2. Download Sysmon from Microsoft Sysinternals: https://learn.microsoft.com/sysinternals/downloads/sysmon
3. Install Sysmon (run PowerShell as Administrator):
   ```powershell
   # extract sysmon.exe to C:\Sysmon or similar
   cd C:\Sysmon
   .\sysmon64.exe -i .\sysmon-config.xml
   ```
4. Verify Sysmon is running:
   ```powershell
   sc query sysmon
   Get-WinEvent -LogName 'Microsoft-Windows-Sysmon/Operational' -MaxEvents 5
   ```
5. Export events to CSV via Event Viewer (Operational log) and copy the CSV back to Kali for analysis.
