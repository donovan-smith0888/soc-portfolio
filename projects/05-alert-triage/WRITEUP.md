# Project 5 — Alert Triage: Ticket A-2703, SERVER-MAIL Phishing

**Worksheets covered:**
- #2 — Completed Alert Ticket Example Practice (`Completed_Alert_Ticket_Example_Practice.pages`, 1 page)

**Source:** Google Cybersecurity Professional Certificate coursework. All ticket details, the hash, and the email below are from the worksheet itself.

## Title / Tools / Scenario / What I did / What I found / What I'd do in a real SOC

**Tools:** Alert ticket triage, VirusTotal, email header and attachment analysis
**Scenario:** A SERVER-MAIL alert fired for a possible phishing attempt and possible download of malware. Triage it: decide whether it is a real threat, how severe it is, and whether to escalate.
**What I did:**
- Read the ticket:
  | Ticket ID | Alert Message | Severity | Ticket status |
  |---|---|---|---|
  | A-2703 | SERVER-MAIL — Phishing attempt possible download of malware | Medium | **Escalated** |
- Read the ticket comments: "The user opened and downloaded a malicious file through a suspected phishing email attempt. Upon downloading the file, a payload of executable files immediately compromised the system. This alert should be escalated because the file attachment has been recognized through VirusTotal as a malicious using a trojan malware. Certain aspects of the email contents also contain very suspicious information including spelling of certain words and also email address."
- Checked the known malicious file hash: `54e6ea47eb04634d3e87fd7787e2136ccfbcc80ade34f246a12cf93bab527f6b`
- Reviewed the email itself:
  - From: Def Communications <76tguyhh6tgftrt7tg.su> <114.114.114.114>
  - Sent: Wednesday, July 20, 2022, 09:30:14 AM
  - To: <hr@inergy.com> <176.157.125.93>
  - Subject: Re: Infrastructure Egnieer role
  - Body: "Dear HR at Ingergy, I am writing for to express my interest in the engineer role posted from the website. There is attached my resume and cover letter. For privacy, the file is password protected. Use the password paradise10789 to open. Thank you, Clyde West"
  - Attachment: filename="bfsvc.exe"
- Weighed the evidence: the VirusTotal trojan verdict on the hash, the password-protected executable attachment, the misspelled subject ("Egnieer") and body, and the suspicious sender domain and address.

**What I found:** A true positive. The user opened and downloaded a malicious file from a suspected phishing email, and the executable payload compromised the system on download. Severity Medium, ticket status **Escalated** — the right call, because a confirmed trojan download is not something a Tier 1 analyst closes alone.
**What I'd do in a real SOC:** Escalate exactly as I did here — hash, VirusTotal result, and email evidence attached to the ticket — then isolate the affected host, confirm what the payload did, check whether the user entered credentials anywhere, and reset them if so. I would also flag the sender domain for blocking.

## Notes

- The email addresses, IP addresses, hash, and password in this write-up are the fictional values from the coursework scenario, not real indicators. They are reproduced here because they are the evidence the triage decision was based on.
