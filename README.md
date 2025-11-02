# Sysmon Lab Project

This repository provides a small Sysmon lab for learning and detection exercises.
It contains:
- `sysmon-config.xml` — example Sysmon config for Windows (copy to `C:\Sysmon`)
- `sysmon_parser.py` — Python parser to analyze exported Sysmon CSVs
- `sample_sysmon_events.csv` — tiny sample you can test the parser with
- `sysmon_tests.md` — safe test scenarios that generate Sysmon events
- `sigma/powershell_from_explorer.yml` — example Sigma rule
- `docs/INSTALL.md` — install and usage instructions
- `evidence/` — folder for screenshots/log exports

Happy hunting!
