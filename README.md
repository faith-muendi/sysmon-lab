# 🧠 Sysmon Lab — Windows Threat Detection & Sigma Analysis

This project demonstrates how to collect, parse, and analyze **Windows Sysmon logs** using Python and detect suspicious behavior using **Sigma rules**.

---

## 🔍 Project Overview
- Exported Sysmon events from a Windows VM (`Microsoft-Windows-Sysmon/Operational`)
- Parsed the raw XML into structured CSV data using a custom Python parser
- Created and applied a **Sigma rule** to detect suspicious PowerShell activity
- Collected and visualized detection evidence with screenshots

---

## 🧩 Files
| File | Description |
|------|--------------|
| `sysmon_parser.py` | Python script to parse Sysmon XML events from CSV |
| `sysmon_events.csv` | Raw exported Sysmon logs |
| `sysmon_parsed_report.csv` | Parsed and structured event data |
| `sigma_custom/rules/powershell_suspicious.yml` | Custom Sigma rule detecting PowerShell misuse |
| `detections.csv` | Events matched by the Sigma rule |
| `screenshots/` | Screenshots of parsing and detections |

---

## 🖼️ Example Screenshot
![Parser Run](screenshots/parser_run.png)

---

## 💡 Skills Demonstrated
- Windows Sysmon log collection and analysis  
- Threat hunting and detection logic (Sigma rules)  
- Python scripting for log parsing  
- Cross-VM file transfer via VMware Shared Folders & SCP  
- Evidence documentation and SOC workflow simulation  

---

## 🚀 Next Steps
- Integrate with **Wazuh** or **ELK (Elastic Stack)** for real-time alerting  
- Build dashboards for Sigma rule detections  
- Automate periodic parsing with cron jobs  

---

## 👩🏽‍💻 Author
**Faith Muendi**  
Cybersecurity Analyst | SOC | Threat Hunter  
📎 [LinkedIn](https://linkedin.com/in/faith-muendi)

