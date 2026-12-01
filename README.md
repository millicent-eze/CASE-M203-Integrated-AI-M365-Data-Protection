# ICDFA CASE-M203 - Practical Laboratory Package

**Course:** Data Protection for AI and Microsoft 365 Environments

All data is synthetic. Scripts simulate policy analysis locally: they do NOT communicate with Microsoft 365, change any tenant, deploy DLP rules, or emulate actual Copilot enforcement.

## Ubuntu Server setup and SSH from a Linux workstation

1. Install Ubuntu Server 24.04 LTS (or current supported Ubuntu Server) in an isolated VM, provision at least 2 vCPU, 4 GB RAM and 20 GB disk.
2. In the server terminal: `sudo apt update && sudo apt install -y openssh-server python3 python3-venv unzip`.
3. Confirm SSH: `sudo systemctl status ssh`. Discover its private address: `hostname -I`.
4. Create a non-admin lab account if needed and configure SSH key authentication from your Linux workstation. Use an isolated network; do not forward SSH from public internet.
5. From Linux workstation: `ssh labstudent@SERVER_PRIVATE_IP`. Do not use shared production credentials.
6. Transfer this ZIP file: `scp CASE-M203_Student_Lab_Package.zip labstudent@SERVER_PRIVATE_IP:~/`.
7. On Ubuntu Server: `unzip CASE-M203_Student_Lab_Package.zip` then `cd CASE-M203_Student_Lab`.
8. Run tests: `python3 -m unittest discover -s tests -v`.
9. Run investigations: `python3 tools/lab_cli.py full --mode baseline` followed by `python3 tools/lab_cli.py full --mode hardened`.
10. Examine `output/baseline_report.json`, `output/hardened_report.json`, and the generated CSVs. Record screenshots, annotated observations and evidence hashes.

**No real Microsoft 365 tenant, Copilot licence, Purview licence or cloud API key is required.**

## Student deliverables

Completed Lab 01-04 evidence worksheets; a professional PDF report; scripts and evidence in a GitHub repository with a specific commit link; optional demo recording if requested by ICDFA.

## Safeguards

Never upload real students' data, staff records, identity tokens, recovery codes or live audit logs to a public GitHub repository or AI chat system. The lab is an offline synthetic control simulator. All tenant configurations in this course are conceptual mappings only. Additional licensed Microsoft 365 features require authorised test-tenant access and supervisor approval.
