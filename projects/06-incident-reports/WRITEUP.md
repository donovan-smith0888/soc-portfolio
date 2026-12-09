# Project 6 — Incident Reports & Handler Journal

**Worksheets covered:**
- #3 — Completed Incident report analysis — Example (`Completed-Example-of-an-Incident-report-analysis.pages`, 1 page)
- #10 — INCIDENT FINAL REPORT (`INCIDENT_FINAL_REPORT.pages`, 2 pages)
- #11 — Incident Handler's Journal (`Incident_Handler_s_Journal.pages`, 3 pages — one entry; pages 2–3 are blank template copies)
- #12 — Incident Report Analysis (`Incident_Report_Analysis.pages`, 1 page)
- #17 — Security Incident Report (`Security_Incident_Report.pages`, 1 page)

**Source:** Google Cybersecurity Professional Certificate coursework. All summaries, timelines, and recommendations below are from the worksheets themselves.

## 6a. Incident report analysis — Example (intern phishing, customer database)

**Tools:** NIST Cybersecurity Framework — Identify / Protect / Detect
**Scenario:** This morning, an intern reported to the IT department that she was unable to log in to her internal network account. Access logs indicate her account has been actively accessing records in the customer database, even though she is locked out of that account. She received an email this morning asking her to go to an external website to log in with her internal network credentials to retrieve a message. A couple of other employees noticed several customer records are either missing or contain incorrect data.
**What I did:** Applied the NIST functions to the incident:
- **Identify:** The incident management team audited the systems, devices, and access policies involved to find the gaps in security. The intern's login and password were obtained by a malicious attacker and used to access data from the customer database. Upon initial review, it appears that some customer data was deleted from the [worksheet text ends mid-sentence here — not completed in the file].
- **Protect:** New authentication policies: multi-factor authentication (MFA), login attempts limited to three tries, and training for all employees on how to protect login credentials. Additionally, a new protective firewall configuration and investment in an intrusion prevention system (IPS).
- **Detect:** A firewall logging tool and an intrusion detection system (IDS) to monitor all incoming traffic from the internet.
**What I found:** Not only was customer data exposed to a malicious actor, but some data was deleted or manipulated as well. The phishing email was the entry point; the stolen credentials did the damage.
**What I'd do in a real SOC:** Treat a "user locked out but account still active" report as a compromise until proven otherwise — disable the account first, then investigate.

## 6b. INCIDENT FINAL REPORT — forced browsing, 50,000 records, extortion

**Tools:** Incident investigation, web application access-log analysis, incident reporting
**Scenario:** The organization experienced a security incident on December 28, 2022, at 7:20 p.m. PT, during which an individual gained unauthorized access to customer personally identifiable information (PII) and financial information. Approximately 50,000 customer records were affected. Financial impact is estimated at $100,000 in direct costs and potential loss of revenue. The incident is now closed and a thorough investigation has been conducted.
**What I did:** Documented the timeline and investigation:
- **Timeline:** At ~3:13 p.m. PT on December 22, 2022, an employee received an email from an external address. The sender claimed to have stolen customer data and requested a $25,000 cryptocurrency payment in exchange for not releasing it to public forums. The employee assumed it was spam and deleted it. On December 28, 2022, the same employee received another email from the same sender, this time including a sample of the stolen data and an increased demand of $50,000. The same day, the employee notified the security team, who began the investigation. Between December 28 and December 31, 2022, the team concentrated on determining how the data was stolen and the extent of the theft.
- **Investigation:** The security team received the alert and traveled on-site. The root cause was a vulnerability in the e-commerce web application: a forced browsing attack — the attacker accessed customer transaction data by modifying the order number in the URL string of a purchase confirmation page, exposing customer data, which the attacker then collected and exfiltrated. Web application access logs confirmed it: the attacker accessed thousands of purchase confirmation pages, and a single log source showed an exceptionally high volume of sequentially listed customer orders.
- **Response and remediation:** The organization worked with the public relations department to disclose the data breach to customers, and offered free identity protection services to affected customers.
- **Recommendations:** Perform routine vulnerability scans and penetration testing. Implement access controls: allowlisting to allow access to a specified set of URLs and automatically block all requests outside that range, and ensure only authenticated users are authorized to access content.
**What I found:** One unvalidated URL parameter exposed 50,000 records. The extortion emails were the warning — the first one was deleted as spam, and the attacker came back with proof and a doubled demand.
**What I'd do in a real SOC:** Treat an extortion email claiming stolen data as an incident on arrival, not after the sample lands — and check the access logs for sequential-order access patterns, which are the signature of forced browsing.

## 6c. Incident Handler's Journal — healthcare clinic ransomware (5 Ws)

**Tools:** Incident documentation, the 5 Ws (Who / What / When / Where / Why). Tools used: None (as recorded in the journal).
**Scenario:** Entry dated Tuesday, 9:00 a.m. Employees at a health care clinic reported they were unable to access files including medical records in order to do their job, which stopped operations of the clinic. A ransom note was also received stating that an unethical hacker group had encrypted the health care's files and are demanding payment.
**What I did:** Captured the 5 Ws of the incident:
- **Who** caused the incident? Unethical Hacker Group.
- **What** happened? Critical files including patient data were encrypted as a result of a targeted phishing operation. Once the group gained access they deployed ransomware to the system. The group sent out a ransom demanding payment for access to the files.
- **When** did the incident occur? Reported on Tuesday at 9:00 a.m., but could have happened sooner.
- **Where** did the incident happen? A small U.S. health care clinic specializing in delivering primary care.
- **Why** did the incident happen? Employees were tricked into opening an attachment in a phishing email that contained a malicious attachment which installed malware on the computers once downloaded.
**What I found:** A targeted phishing email — not a mass campaign — put ransomware on clinic systems and stopped patient care. The "when" matters: 9:00 a.m. is when it was reported, not necessarily when it happened.
**What I'd do in a real SOC:** Start every incident with the 5 Ws before touching a tool — they decide what to contain first and who needs to know.

## 6d. Incident Report Analysis — ICMP flood / DDoS, unconfigured firewall

**Tools:** NIST Cybersecurity Framework — Identify / Protect / Detect / Respond / Recover
**Scenario:** Today the organization's network services suddenly stopped responding. Normal internal network traffic by employees could not access any network-related resources. This was due to an influx of ICMP packet requests overloading the network. The incident is being investigated by the cybersecurity team — there is evidence a malicious threat actor was able to breach the network because of an unconfigured firewall.
**What I did:** Applied the NIST functions:
- **Identify:** The cybersecurity team investigated and found a malicious threat actor sent a wave of ICMP pings through the organization's network because of an unconfigured firewall. The vulnerability in the firewall allowed the threat actor to overwhelm the company's network through a DDoS attack.
- **Protect:** The network security team will be adding an IDS/IPS system to filter out some ICMP traffic based on suspicious characteristics.
- **Detect:** A source IP address verification on the firewall to check for spoofed IP addresses on incoming packets.
- **Respond:** The team responded by blocking incoming ICMP packets and stopping all non-critical network services offline.
- **Recover:** The team will be restoring all critical network services.
**What I found:** The firewall was the gap — unconfigured, so the flood reached the network unimpeded. Blocking ICMP and taking non-critical services offline stopped the bleeding; IDS/IPS and source IP verification are the lasting fixes.
**What I'd do in a real SOC:** After recovery, verify the firewall configuration change actually holds — an unconfigured firewall is a finding, not just a cause.

## 6e. Security Incident Report — HTTP brute force, malware redirect

**Tools:** HTTP (application layer), tcpdump, sandbox analysis
**Scenario:** A disgruntled employee used a brute force attack, repeatedly trying different known default passwords for the administrative account until successful. Upon access they used malware to write a script in the website for yummyrecipesforme.com that will prompt users to download and run a file for access to the website, then direct traffic from the original website to a fake version. Multiple customers reported the incident.
**What I did:**
- **Section 1 — protocol:** The network protocol involved is HTTP on the application layer, as the malicious code the threat actor is using redirects users to a web domain they weren't trying to access.
- **Section 2 — document the incident:** Security analysts used a sandbox environment to observe and report the behavior of the website. Using the network protocol analyzer tcpdump and observing the logs, they found the connection directly to the original website has a prolonged DNS connection time of two minutes. Once the connection is established, a log file shows the browser requesting data from the website with the HTTP: GET method, which could be the malicious file. Once the data request is finished, there is a change in the logs showing rerouted traffic with a new DNS request to a new IP number, domain name, and port number (greatrecipesforme.com).
- **Section 3 — remediation:** Multiple remediations were considered, but the first should be updating password policies for users, plus some sort of MFA so the attack surface is lessened.
**What I found:** Default admin passwords were the entry point; the redirect was the payload. The tcpdump evidence — a two-minute DNS connection, then a reroute to greatrecipesforme.com — is what proves the redirect rather than a site outage.
**What I'd do in a real SOC:** Force a password reset and enable MFA on the admin account first, then take the malicious script down — remediation order matters when the attacker still has a working login.

> Cross-reference: the tcpdump log analyzed in this report is written up in full in Project 7 (Network Traffic Analysis).
