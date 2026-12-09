# Project 10 — Risk Assessment

**Worksheets covered:**
- #16 — Risk Register (`Risk_Register.pages`, 2 pages)
- #19 — Security Risk Assessment Report (`Security_Risk_Assessment_Report.pages`, 1 page)
- #22 — Vulnerability Assessment Report (`Vulnerability_Assessment_Report.pages`, 2 pages)

**Source:** Google Cybersecurity Professional Certificate coursework. All scores, systems, and answers below are from the worksheets themselves.

## 10a. Risk Register — a bank's risks, scored

**Tools:** Risk scoring — Risk = Likelihood × Severity, each scored 1–3 (1 = low, 2 = moderate, 3 = high)
**Scenario:** Operational environment: the bank is located in a coastal area with low crime rates. Many people and systems handle the bank's data — 100 on-premise employees and 20 remote employees. The customer base includes 2,000 individual accounts and 200 commercial accounts. The bank's services are marketed by a professional sports team and ten local businesses in the community. There are strict financial regulations requiring the bank to secure its data and funds, like having enough cash available each day to meet Federal Reserve requirements.
**What I did:** Scored each risk to the asset at risk (Funds) by likelihood × severity:

| Risk | Description | Likelihood | Severity | Priority (Risk) |
|---|---|---|---|---|
| Business email compromise | An employee is tricked into sharing confidential information | 3 | 3 | **9** |
| Compromised user database | Customer data is poorly encrypted | 2 | 3 | **6** |
| Financial records leak | A database server of backed up data is publicly accessible | 2 | 3 | **6** |
| Theft | The bank's safe is left unlocked | 1 | 3 | **3** |
| Supply chain disruption | Delivery delays due to natural disasters | 1 | 3 | **3** |

**What I found:** Business email compromise is the top priority at 9 — high likelihood and high severity. Two risks tie at 6 (compromised user database, financial records leak). Theft and supply chain disruption score 3: low likelihood, but severity 3, so they still matter if they happen.
**What I'd do in a real SOC:** Fix in priority order — the 9 first — and keep the register live, because a risk scored 3 today moves when a control lands or a new threat appears.

## 10b. Security Risk Assessment Report — three hardening tools

**Tools:** Hardening — Password Policies, Multi-Factor Authentication (MFA), Firewall Maintenance
**Scenario:** Select up to three hardening tools and methods to implement, and explain the recommendations.
**What I did:**
- **Part 1 — selected tools:** Password Policies, Multi-Factor Authentication, and Firewall Maintenance.
- **Part 2 — reasoning:** Password Policies will improve the previous vulnerability of employees sharing passwords and the admin password being set to default. This vulnerability allows threat actors to easily use the brute force attack and gain access. This method only needs to be implemented once. Multi-Factor Authentication will allow for another layer of access security by allowing users to verify their identity before giving access, and will help protect against brute force attacks in the case of this security data breach. This method only needs to be implemented once. Firewall Maintenance is essential for identifying and filtering out any network traffic from your network. Being that this is a social media organization, a lot of the work entails network traffic, and an up-to-date firewall would make sure only wanted traffic is coming in or out. This method should be done regularly to make sure firewall rules are updated for the latest threats.
**What I found:** Two of the three fixes are one-time (password policies, MFA); firewall maintenance is ongoing — and it is the one most likely to drift if nobody owns it.
**What I'd do in a real SOC:** Put the recurring control (firewall maintenance) on a schedule with an owner; one-time controls still need a check that they actually stayed in place.

## 10c. Vulnerability Assessment Report — Linux/MySQL database server

**Tools:** Vulnerability assessment, NIST SP 800-30 Rev. 1
**Scenario:** Vulnerability Assessment Report, 1st January 20XX. System description: the server hardware consists of a powerful CPU processor and 128GB of memory. It runs on the latest version of the Linux operating system and hosts a MySQL database management system. It is configured with a stable network connection using IPv4 addresses and interacts with other servers on the network. Security measures include SSL/TLS encrypted connections. Scope: the assessment relates to the current access controls of the system and covers three months, from June 20XX to August 20XX. NIST SP 800-30 Rev. 1 is used to guide the risk analysis of the information system.
**What I did:** Answered the Purpose questions:
- How is the database server valuable to the business? The company stores all of its information in the database server, which could include confidential information.
- Why is it important to secure the data on the server? Because of compliance regulations involving customers' information and also company information, which could destabilize everyday operations.
- How might the server impact the business if it were disabled? If disabled, employees would be unable to access the data needed to keep operations up and running, which include querying, requesting.
- Risk Assessment table: the worksheet's only row is explicitly an example — "E.g. Competitor | Obtain sensitive information via exfiltration | Likelihood 3 | Severity 3 | Risk 9". It is labelled "E.g." in the file, so it is presented here as an example row, not as an assessed finding.
**What I found:** The system description and purpose are complete, but the assessment itself is unfinished in the worksheet (see below).
**What I'd do in a real SOC:** Complete the risk assessment table with real assessed risks before the report goes to stakeholders — a report with only an example row is not ready to drive decisions.

## Open items — not filled in, not invented

- **Approach section (#22):** the worksheet contains only the section description and three prompt questions (rationale for selecting the risks evaluated; how likelihood and severity scores were derived; limitations of the assessment). No approach was written. Marked as unfilled.
- **Remediation Strategy section (#22):** the worksheet contains only the section description and three prompt questions (controls currently implemented; controls that can reduce the risks evaluated; how the results will improve overall security). No remediation strategy was written. Marked as unfilled.
