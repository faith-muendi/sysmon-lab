# Sysmon Safe Test Scenarios

Run these on a Windows VM with Sysmon installed to generate events:
- Open Notepad: creates a ProcessCreate event.
- Run `cmd.exe /c "echo test > C:\temp\sysmon_test.txt"` — creates file activity.
- Using PowerShell: `Start-Process notepad` or `powershell -Command "New-Item C:\temp\pstest.txt -ItemType File"`

Exporting logs:
- Open Event Viewer -> Applications and Services Logs -> Microsoft -> Windows -> Sysmon -> Operational
- Right-click -> Save All Events As -> CSV
