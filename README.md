# Donovan Smith — SOC Portfolio

Junior SOC Analyst · SOC Tier 1 · Junior Cybersecurity Analyst
Washington, DC Metro / Remote · [LinkedIn](https://www.linkedin.com/in/donovan-s-612b5472) · GitHub: [donovan-smith0888](https://github.com/donovan-smith0888) · TryHackMe: [smithda9](https://tryhackme.com/p/smithda9)

Security+ certified IT support professional with hands-on SOC lab experience in SIEM monitoring (Splunk), security alert triage, log analysis, and incident response. Tier 1–2 support at VCU Health System, May 2012–Aug 2014.

**Certifications:** CompTIA Security+ (SY0-701), April 2025 · Google Cybersecurity Professional Certificate, September 2024
**Training:** TryHackMe — 43 completed rooms (public profile, live check Dec 8, 2026), rooms toward Cybersecurity 101 & SOC Level 1 — no path certificate shown on the public profile, so paths are not claimed as completed here
**Tools:** Splunk, Wireshark, Python (log parsing, file automation), SQL, tcpdump, Windows/Linux, TCP/IP, DNS, DHCP
**Frameworks:** MITRE ATT&CK, NIST Cybersecurity Framework, NIST SP 800-30 Rev. 1, NIST SP 800-53

> **About this portfolio:** every project below is lab or coursework from the Google Cybersecurity Professional Certificate (completed September 2024) — clearly labelled as such. My professional SOC experience is labs only, and I say so honestly. No real employer data, no patient/PHI data, no real IPs, passwords, or internal screenshots. Lab IPs and hostnames are the fictional ones from the coursework (e.g. yummyrecipesforme.com, 203.0.113.22).
>
> **Source:** Google Cybersecurity worksheets, written up in full in `projects/` — one WRITEUP.md per project group. Each write-up lists the worksheet(s) it covers at the top, so a reviewer can trace every claim back to the coursework.

---

## TryHackMe — SOC-relevant rooms (curated)

**Profile:** [smithda9](https://tryhackme.com/p/smithda9) · Joined Jan 2026 · United States
**Stats (public profile, live check Dec 8, 2026, no login):** 43 completed rooms (header count) · Rank 0x7 Adept · Capability score 35 · Top 15% · Highest streak 14 · 916 events in the last year, concentrated Jan–Apr 2026 · 9 badges: Blue, Metasploitable, 7 Day Streak, cat linux.txt, World Wide Web, Webbed, Networking Nerd, 3 Day Streak, First Four · Top tools listed: Wireshark, Nmap, dirb, getpid, Dirbuster, Windows, Linux, Web, MacOs

These are the rooms most relevant to Junior SOC / Tier 1 work, grouped by skill — not a dump of every room title. The full list is in `TRYHACKME-ROOMS.md`.

- **Defensive / SOC:** Defensive Security Intro, Intro to Defensive Security, Blue
- **Networking:** Introduction to Networking, What is Networking?, DNS in detail, Nmap
- **Systems:** Linux Fundamentals Part 1–3, Windows Fundamentals 1–3, The Operating System
- **Web:** HTTP in Detail, How Websites Work, Web Application Basics

> **Honest note on paths:** the public profile shows "No path certificates yet" for learning paths, so Cybersecurity 101 and SOC Level 1 are **not** claimed here as completed paths. These rooms are listed as completed rooms toward those paths. The profile's "Show all" list showed 41 entries / 30 unique titles, with repeats across pages — 2 short of the 43 header count, with no explanation on the page. The full 30 are listed in `TRYHACKME-ROOMS.md`, repeats and gap noted, nothing added to fill it.

---

## 1. SQL Log Investigation — narrowing a login-threat hunt

**Tools:** SQL (filters: `WHERE`, `AND` / `OR` / `NOT`, `LIKE` with `%` wildcards)
**Scenario:** As a security professional at a large organization, investigate potential security issues involving login attempts and employee machines, using the `log_in_attempts` and `employees` tables.
**What I did:** Wrote 6 filtered queries: after-hours failed logins (`login_time > '18:00' AND success = FALSE`); logins on 2022-05-09 or 2022-05-08; logins outside Mexico (`NOT country LIKE 'MEX%'`); Marketing staff in East offices; Finance or Sales staff; all employees not in IT.
**What I found:** 19 after-hours failed login records — a genuine security issue, since it could mean threat actors probing the system after hours. The remaining queries narrowed the population whose machines most needed security updates.
**What I'd do in a real SOC:** Use the same filter pattern to scope an investigation fast — time window first, then geography, then the affected population — and document each query so the hunt is reproducible.

Full write-up: `projects/04-sql-investigation/WRITEUP.md`

---

## 2. Alert Triage — Ticket A-2703, SERVER-MAIL phishing (Medium, Escalated)

**Tools:** Alert ticket triage, VirusTotal, email header / attachment analysis
**Scenario:** A SERVER-MAIL alert fired: a user may have opened a phishing email and downloaded malware.
**What I did:** Reviewed the alert and the email: from "Def Communications" / Clyde West, sent Wednesday, July 20, 2022, 09:30:14 AM, subject "Re: Infrastructure Egnieer role", with a password-protected attachment `bfsvc.exe` (password "paradise10789" in the body). Checked the file hash `54e6ea47eb04634d3e87fd7787e2136ccfbcc80ade34f246a12cf93bab527f6b` — VirusTotal flagged it as malicious trojan malware. Noted the spelling errors and suspicious sender address as supporting evidence.
**What I found:** The user opened and downloaded a malicious file; on download, a payload of executable files compromised the system. Severity Medium, ticket status **Escalated**.
**What I'd do in a real SOC:** Escalate exactly as I did here — with the hash, the VirusTotal result, and the email evidence attached — then isolate the host, confirm the payload's impact, and reset any credentials the user entered.

Full write-up: `projects/05-alert-triage/WRITEUP.md`

---

## 3. Incident Reports & Handler Journal — five write-ups, one method

**Tools:** NIST Cybersecurity Framework (Identify / Protect / Detect / Respond / Recover), incident documentation, the 5 Ws
**Scenario:** Five coursework incident reports, each a different attack: a phishing-driven customer-database breach; a forced-browsing extortion case; a healthcare-clinic ransomware attack; an ICMP flood / DDoS; and an HTTP brute-force redirect.
**What I did:** For each incident I documented the summary, applied the NIST functions, and wrote the response and remediation. Examples: the intern-phishing case (MFA, login attempts limited to three, employee training, new firewall config, IPS, firewall logging + IDS); the Dec 28, 2022 final report (50,000 customer PII/financial records, $100,000 impact, $25,000 → $50,000 crypto extortion, forced browsing via the order number in the URL, allowlisting, authenticated-only access, routine vulnerability scans and pen testing); the ICMP flood (unconfigured firewall, block incoming ICMP, IDS/IPS, source IP verification); the HTTP brute-force case (disgruntled employee, default admin passwords, malware redirecting yummyrecipesforme.com to a fake greatrecipesforme.com, password policies + MFA).
**What I found:** The same pattern repeats: a small control gap (phished credentials, default passwords, an unconfigured firewall, an unvalidated URL parameter) becomes a large incident. The handler's journal entry (Tuesday, 9:00 a.m., small U.S. healthcare clinic, ransomware via phishing attachment, medical records encrypted) shows the same discipline at the start of an incident — Who / What / When / Where / Why, before tools.
**What I'd do in a real SOC:** Document the same way — timeline first, then evidence, then the NIST-mapped response — so the next analyst can pick up the case without re-doing the investigation.

Full write-ups: `projects/06-incident-reports/WRITEUP.md`

---

## 4. Network Traffic Analysis — DNS, ICMP, SYN flood & tcpdump

**Tools:** tcpdump, DNS, ICMP, TCP (3-way handshake), HTTP
**Scenario:** Three linked coursework analyses of network logs for a client website (yummyrecipesforme.com) that users could not reach.
**What I did:** Read the DNS and ICMP traffic log: UDP port 53 unreachable, ICMP echo reply "udp port 53 unreachable, length 320", incident at 1:24 p.m. (32.192571 seconds). Read the SYN-flood report: a web server processing SYN requests normally, then an abnormal number of SYN requests from an unfamiliar IP, then failed communication errors to legitimate visitors — a direct DoS SYN flood, explained through the SYN / SYN-ACK / ACK handshake. Read the full tcpdump log: DNS lookup for yummyrecipesforme.com → 203.0.113.22, TCP handshake, HTTP GET /, then a second DNS lookup for greatrecipesforme.com → 192.0.2.17 with the same handshake and GET — the redirect from the Security Incident Report in Project 3.
**What I found:** Most likely cause of the DNS case: the DNS server was unable to identify an IP address for the requested domain, and/or the receiving DNS port shut down from too many requests. The SYN case: the flood overwhelmed the server until it stopped taking new connections. The tcpdump case: a prolonged DNS connection (about two minutes), then rerouted traffic to a new IP, domain, and port.
**What I'd do in a real SOC:** Correlate the packet evidence with the SIEM alert before escalating — the log, not the symptom, is what proves the attack type.

Full write-ups: `projects/07-network-analysis/WRITEUP.md`

---

## 5. Python Allow-List Automation — updating access by IP

**Tools:** Python (`open()`, `with`, `.read()`, `.split()`, `for`, `.remove()`, `"\n".join()`, `.write()`)
**Scenario:** At a healthcare company, access to restricted content (including patient records) is controlled by an allow list of IP addresses in `allow_list.txt`. A separate remove list identifies IPs that should no longer have access. Automate updating the file.
**What I did:** Built the algorithm in two versions — a shorter walkthrough and a full 5-page version: assign `import_file = "allow_list.txt"`, open it for reading with `with open(import_file, "r") as file`, `.read()` into `ip_addresses`, `.split()` into a list, loop `for element in remove_list`, remove each element found in the list with `.remove()`, `"\n".join(ip_addresses)` back to a string, and rewrite the file with `with open(import_file, "w") as file` and `.write(ip_addresses)`.
**What I found:** The algorithm keeps security documentation current automatically — the file is rewritten with only authorized IPs, so revoked addresses can no longer reach restricted content.
**What I'd do in a real SOC:** Add logging of what was removed and when, and a dry-run mode, before running it against a production allow list.

📎 Code: `projects/08-python-allow-list/allow_list.py` — reconstructed only from the worksheet's own code snippets. Full write-up: `projects/08-python-allow-list/WRITEUP.md`

---

## 6. Linux File Permissions — who can read, write, and execute what

**Tools:** Linux file permissions (user / group / other — read, write, execute)
**Scenario:** Document the file structure and permissions of `/home/researcher2/projects` and its `drafts` subdirectory.
**What I did:** Listed all five files and the subdirectory with their permissions: `project_k.txt` (user/group/other read+write), `project_m.txt` (user read+write, group read, other none), `project_r.txt` and `project_t.txt` (user/group read+write, other read), `.project_x.txt` (user read+write, group write, other none), `drafts/` (user read+write+execute, group execute, other none).
**What I found:** Permissions are inconsistent across files that sit in the same directory — e.g. `project_k.txt` is world-writable while `project_m.txt` gives other users nothing. That inconsistency is itself a finding: over-permissive files are the ones that leak.
**What I'd do in a real SOC:** Treat a permission listing like an access review — flag world-writable files, confirm who actually needs write access, and tighten to least privilege.

Full write-up: `projects/09-linux-permissions/WRITEUP.md`

---

## 7. Risk Assessment — register, hardening & vulnerability assessment

**Tools:** Risk scoring (Risk = Likelihood × Severity, 1–3 scale), NIST SP 800-30 Rev. 1, hardening controls
**Scenario:** Three coursework assessments: a bank's risk register, hardening recommendations for a social media organization, and a vulnerability assessment of a Linux/MySQL database server.
**What I did:** Scored the bank's risks (100 on-premise + 20 remote employees; 2,000 individual + 200 commercial accounts): business email compromise 3×3=9, compromised user database 2×3=6, financial records leak 2×3=6, theft (safe left unlocked) 1×3=3, supply chain disruption 1×3=3. Recommended three hardening tools — Password Policies, MFA, and Firewall Maintenance — with the reasoning for each (default/shared passwords enabled brute force; MFA adds a second layer; firewall maintenance filters unwanted traffic, done regularly). For the vulnerability assessment (1 January 20XX; Linux server, 128GB RAM, MySQL, IPv4, SSL/TLS; scope: access controls, June–August 20XX, guided by NIST SP 800-30 Rev. 1), I answered the Purpose questions: the database holds all company information including confidential data, it must be secured for compliance, and if disabled, employees could not query or request the data they need to operate.
**What I found:** The highest-priority risk is the one with both high likelihood and high severity — business email compromise at 9. The vulnerability assessment's example risk row (a competitor obtaining sensitive information via exfiltration, 3×3=9) is labelled "E.g." in the worksheet — it is an example, not an assessed finding.
**What I'd do in a real SOC:** Score first, then fix in priority order — and keep the register live, because a risk scored 3 today can move when a control lands.

Full write-ups: `projects/10-risk-assessment/WRITEUP.md`

---

## 8. Access Control & Data Protection — least privilege

**Tools:** NIST SP 800-53 AC-6 (least privilege), access review
**Scenario:** A sales manager shared an internal-only folder (unannounced product, customer analytics, promotional materials) with the team and never revoked access. A sales rep then shared the wrong link on a video call with a business partner, who posted it on social media.
**What I did:** Identified the control failure: least privilege was not applied — the rep was given the whole folder instead of only what they needed. Cited NIST SP 800-53 AC-6: only the minimal access and authorization required to complete a task should be provided. Recommended: restrict access to sensitive resources based on user role, automatically revoke access after a period of time, keep activity logs of provisioned user accounts, and regularly audit user privileges.
**What I found:** The leak needed no malware and no outside attacker — an over-broad share plus a human slip was enough.
**What I'd do in a real SOC:** Audit standing access, not just incident access — the share that stays open after the meeting is the vulnerability.

Full write-up: `projects/11-access-control-data-protection/WRITEUP.md`

---

## 9. Threat Modeling, Asset Inventory & the Human Factor

**Tools:** PASTA threat modeling, asset inventory & data classification, social engineering analysis
**Scenario:** Four coursework pieces on seeing the organization the way an attacker does: a PASTA analysis of a sneaker-company app, a home asset inventory, a found-USB exercise, and a survey of security organizations.
**What I did:** PASTA — Stage I (define business and security objectives: the app processes transactions and back-end authentication; PCI DSS applies because buyers need multiple payment options); Stage II (define the technical scope: API, PKI, AES, SHA-256, SQL — and prioritized SQL, because back-end processing with SQL is vulnerable to SQL injection, including credential hijacking and unauthorized server access). Asset inventory — catalogued 6 home assets with network access, owner, location, and sensitivity (router: Confidential; desktop: Restricted; guest smartphone: Internal-only; printer: Confidential; webcam: Internal-only; storage device: Restricted), using the categories Restricted (need-to-know), Confidential (limited to specific users), Internal-only (users on-premises), Public (anyone). USB exercise — a found drive held a shift schedule, a new-hire letter (the most PII), and an employee budget (sensitive work file); personal and work files should never be mixed; an attacker could use shift knowledge against other employees (Jorge / the hospital) and the budget for insight into financial decisions. Security organizations — my interests are Threat Detection, Incident Response, and Protecting Data, People and Assets; the organizations I studied are the Cyber Threat Alliance, the Center for Internet Security (CIS Controls and CIS Benchmark), and the National Cybersecurity Alliance.
**What I found:** Classification drives everything else — you cannot protect what you have not inventoried, and you cannot prioritize what you have not modelled.
**What I'd do in a real SOC:** Start an investigation from the asset inventory, not from the alert — knowing what an asset holds and who can reach it decides the severity.

Full write-ups: `projects/12-threat-modeling-asset-inventory/WRITEUP.md`

---

## Worksheet map — worksheets covered by these 9 projects

| Worksheet | Project |
|---|---|
| Apply filters to SQL queries | 1 SQL Log Investigation |
| Completed Alert Ticket A-2703 | 2 Alert Triage |
| Completed Incident report analysis — Example | 3 Incident Reports |
| Current File Permissions | 6 Linux File Permissions |
| Cybersecurity Incident Report: Network Traffic Analysis | 4 Network Traffic Analysis |
| Cybersecurity Incident Report: network attack SYN | 4 Network Traffic Analysis |
| Data Leak Worksheet | 8 Access Control & Data Protection |
| Home Asset Inventory Exercise | 9 Threat Modeling, Asset Inventory & Human Factor |
| INCIDENT FINAL REPORT | 3 Incident Reports |
| Incident Handler's Journal | 3 Incident Reports |
| Incident Report Analysis | 3 Incident Reports |
| Parking Lot USB Exercise | 9 Threat Modeling, Asset Inventory & Human Factor |
| PASTA Worksheet | 9 Threat Modeling, Asset Inventory & Human Factor |
| Portfolio Activity: Updating file through Python Algorithm | 5 Python Allow-List Automation |
| Risk Register | 7 Risk Assessment |
| Security Incident Report | 3 Incident Reports |
| Security Organization Worksheet | 9 Threat Modeling, Asset Inventory & Human Factor |
| Security Risk Assessment Report | 7 Risk Assessment |
| TCPDump Traffic Log Practice | 4 Network Traffic Analysis |
| Update a file through a Python algorithm | 5 Python Allow-List Automation |
| Vulnerability Assessment Report | 7 Risk Assessment |

## How to use this repo

- **Hiring managers:** start with Project 2 (alert triage — the closest to day-to-day SOC work), then Project 1 (SQL investigation) and Project 5 (Python automation). TryHackMe is up front in its own section — curated SOC rooms first, full 30-room list in `TRYHACKME-ROOMS.md`.
- **One-page version:** see `Donovan Smith - SOC Portfolio (one-page).docx` — the condensed version of this README.

In progress: Splunk triage, Wireshark packet analysis, and Python log analysis write-ups in progress — to be added when screenshots/scripts are ready.
