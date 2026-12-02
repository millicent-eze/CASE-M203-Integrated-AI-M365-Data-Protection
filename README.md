# CASE-M203: Integrated AI and Microsoft 365 Data Protection Validation

A practical cybersecurity assessment focused on Microsoft 365 data protection, identity and access governance, Data Loss Prevention (DLP), AI interaction security, audit investigation and privacy risk assessment.

## Project Overview

This project evaluates how sensitive organisational information can be exposed through excessive sharing permissions, weak identity controls and unsafe AI interactions.

Using synthetic organisational data and offline security simulations, I conducted baseline and hardened configuration assessments across four laboratory modules.

The objective was to identify security weaknesses, evaluate proposed controls, document residual risks and develop a structured approach to protecting sensitive information in Microsoft 365 and AI-enabled workflows.

**Important:** All datasets are synthetic. The laboratory scripts operate locally and do not connect to a live Microsoft 365 tenant, deploy Microsoft Purview policies or enforce Microsoft Entra ID controls.

## Project Objectives

- Assess data classification and information-sharing risks.
- Evaluate identity permissions, MFA and least-privilege access.
- Test how sensitive information is handled in AI interactions.
- Examine synthetic audit events and identify suspicious activity.
- Conduct a privacy impact assessment for an AI-assisted student records workflow.
- Compare baseline and hardened security configurations.
- Develop practical recommendations for improving data protection and security governance.

## Laboratory Modules

### Lab 01 – Data Classification and Information Protection

**Focus:** Data classification, sensitivity labels, sharing permissions and DLP.

Activities:
- Examined a synthetic inventory of 12 organisational documents.
- Identified classification mismatches and excessive sharing permissions.
- Compared baseline and hardened document configurations.
- Completed a Data Classification Register.
- Evaluated recommended access restrictions and information-protection controls.

**Result:** The baseline configuration contained five high-severity findings. The hardened simulation reduced the findings to zero.

### Lab 02 – Identity, Permissions and Oversharing

**Focus:** Identity governance, MFA, access control and least privilege.

Activities:
- Evaluated six user-access scenarios.
- Examined internal and external user permissions.
- Tested access to sensitive records under baseline and hardened configurations.
- Evaluated MFA requirements and appropriate access restrictions.
- Completed an Access Control Test Log.

**Result:** Two baseline access scenarios that presented security concerns were denied under the hardened simulation, while legitimate access scenarios remained permitted.

### Lab 03 – DLP and AI Interaction Security

**Focus:** Sensitive information exposure through AI workflows.

Activities:
- Evaluated ten synthetic AI interaction scenarios.
- Compared baseline and hardened DLP outcomes.
- Identified sensitive student, finance, donor, incident and credential-related information.
- Examined risks associated with submitting organisational information to external AI services.
- Completed a DLP Test Register.
- Developed recommendations for approved AI usage and sensitive-data protection.

**Result:** The baseline simulation allowed all ten prompts. The hardened simulation blocked six and permitted four.

### Lab 04 – Audit Investigation and Privacy Impact Assessment

**Focus:** Security monitoring, audit investigation, risk assessment and privacy governance.

Activities:
- Investigated eight synthetic audit events.
- Identified five flagged events requiring further investigation.
- Completed an Audit Investigation Log.
- Developed an eight-item Risk Register using likelihood and impact ratings.
- Conducted a privacy impact assessment for an AI-assisted student records workflow.
- Developed a phased security deployment recommendation.

**Result:** The historical audit events remained unchanged between baseline and hardened assessments. This demonstrates the distinction between improving current controls and investigating historical activity.

## Baseline vs Hardened Results

| Assessment | Baseline | Hardened |
|---|---:|---:|
| Lab 01 – High-severity findings | 5 | 0 |
| Lab 02 – Access scenarios denied | 0 | 2 |
| Lab 03 – AI prompts blocked | 0 | 6 |
| Lab 04 – Historical events flagged | 5 | 5 |

These results reflect the tested synthetic scenarios, not a guarantee of security in a production environment.

## Security Controls Evaluated and Recommended

The assessment considered the following security capabilities:

- Microsoft Purview sensitivity labels and Data Loss Prevention.
- Microsoft Entra ID identity and access governance.
- Multi-factor authentication.
- Role-Based Access Control (RBAC).
- Least-privilege access and access reviews.
- Secure AI usage and sensitive-data minimisation.
- Audit logging and security investigations.
- Privacy impact assessments and data protection governance.
- Staff security awareness and phishing simulations.
- Incident response and continuous monitoring.

These are proposed control mappings and recommendations. They were not deployed to a live Microsoft 365 environment during this project.

## Technology and Tools

- Ubuntu Server and Ubuntu Workstation
- Python 3
- Git and GitHub
- CSV and JSON datasets
- Linux command-line tools
- Python unittest
- Microsoft 365 security concepts
- Microsoft Purview and Microsoft Entra ID control concepts

## Repository Structure

```text
CASE-M203_Student_Lab/
│
├── data/                 # Synthetic laboratory datasets
├── docs/                 # Project documentation and references
├── evidence/
│   └── screenshots/      # Practical evidence from Labs 1–4
├── output/               # Baseline and hardened results
├── policies/             # Baseline and hardened policy configurations
├── tests/                # Automated laboratory tests
├── tools/                # Laboratory command-line tools
├── worksheets/           # Completed assessment registers
├── populate_register.py
├── README.md
└── .gitignore
```

## Reproducing the Laboratory Tests

The project uses Python 3 and the included synthetic datasets.

From the project root, run:

```bash
python3 -m unittest discover -s tests -v
```

Run the baseline assessment:

```bash
python3 tools/lab_cli.py full --mode baseline
```

Run the hardened assessment:

```bash
python3 tools/lab_cli.py full --mode hardened
```

Run individual assessments:

```bash
python3 tools/lab_cli.py dlp --mode baseline
python3 tools/lab_cli.py dlp --mode hardened

python3 tools/lab_cli.py audit --mode baseline
python3 tools/lab_cli.py audit --mode hardened
```

Generated results are saved in the `output/` directory.

## Key Findings and Lessons

The assessment demonstrated that:

1. Correct data classification must be supported by appropriate access permissions.
2. Sensitivity labels alone do not automatically remove existing excessive sharing permissions.
3. AI services can introduce additional exposure risks when users submit sensitive organisational information.
4. MFA and least-privilege controls help reduce inappropriate access.
5. Audit records provide investigative evidence but must be interpreted carefully and in context.
6. Historical audit events remain important even after current security configurations are improved.
7. Privacy and security controls require continuous validation, staff awareness and accountable governance.

## Deployment Recommendation

The recommended approach is a controlled implementation rather than immediate organisation-wide deployment.

Before full deployment, an organisation should complete:

- Data-owner and privacy-governance reviews.
- AI provider security and privacy assessments.
- Licensing and workload compatibility checks.
- Policy testing and controlled pilot deployment.
- Formal security and privacy reviews.
- Remediation of identified weaknesses.
- Documented approval before production rollout.

Continuous monitoring, access reviews and periodic security assessments should follow deployment.

## Limitations

This project was conducted using synthetic data and offline simulations.

It did not:
- Connect to a live Microsoft 365 tenant.
- Deploy or enforce actual Microsoft Purview policies.
- Configure live Microsoft Entra Conditional Access policies.
- Access real student, employee or financial records.
- Validate production licensing or tenant-specific capabilities.

The results demonstrate laboratory control behaviour under defined test conditions and should not be interpreted as production security certification.

## Project Evidence

## Final Assessment Report and Project Evidence

The final assessment report is included in this repository:

**[Download the CASE-M203 Final Assessment Report](report/CASE-M203_Final_Assessment_Report.pdf)**

The report documents the laboratory methodology, baseline and hardened results, security findings, audit investigation, risk register, privacy impact assessment and deployment recommendations.

The repository also contains:
- Synthetic datasets used in the four laboratory modules.
- Baseline and hardened assessment outputs.
- Completed classification, access-control, DLP, audit and risk registers.
- Screenshots documenting practical activities across all four laboratory modules.
- Python scripts and automated tests.
- Instructions for reproducing the laboratory assessments.

## Author

**Millicent Eze**

Cloud Security | DevSecOps | AI Security Engineering

GitHub: https://github.com/millicent-eze

---

*CASE-M203 – Integrated AI and Microsoft 365 Data Protection Validation Laboratory.*
