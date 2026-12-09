# Project 11 — Access Control & Data Protection

**Worksheets covered:**
- #8 — Data Leak Worksheet (`Data_Leak_Worksheet.pages`, 3 pages)
- #4 — Access Controls Worksheet (`Access_Controls_Worksheet.pages`, 1 page — BLANK, see below)

**Source:** Google Cybersecurity Professional Certificate coursework. All incident details, control analysis, and recommendations below are from the worksheet itself.

## 11a. Data Leak Worksheet — least privilege (NIST SP 800-53 AC-6)

**Tools:** NIST Cybersecurity Framework (CSF) structure, NIST SP 800-53 — control AC-6, least privilege
**Scenario — incident summary:** A sales manager shared access to a folder of internal-only documents with their team during a meeting. The folder contained files associated with a new product that has not been publicly announced. It also included customer analytics and promotional materials. After the meeting, the manager did not revoke access to the internal folder, but warned the team to wait for approval before sharing the promotional materials with others. During a video call with a business partner, a member of the sales team forgot the warning from their manager. The sales representative intended to share a link to the promotional materials so the business partner could circulate the materials to their customers. However, the sales representative accidentally shared a link to the internal folder instead. Later, the business partner posted the link on their company's social media page, assuming that it was the promotional materials.
**What I did:** Analyzed the leak against the control **Least privilege**:
- **Issue(s):** The factors that led to the security leak were that the principle of least privilege was not effectively used. The manager should have given the representative access to only what they needed instead of the whole folder, and in turn would have prevented the issue from occurring.
- **Review:** NIST SP 800-53: AC 6 addresses that only the minimal access and authorization required to complete a task or function should be provided to users. (The worksheet also notes the CSF's structure: a broad security function, then more specific as it branches to category, subcategory, and individual security controls — and that SP 800-53 is a set of guidelines for securing the privacy of information systems, with references commonly hyperlinked to the guidelines they relate to.)
- **Recommendation(s):**
  - Restrict access to sensitive resources based on user role.
  - Automatically revoke access to information after a period of time.
  - Keep activity logs of provisioned user accounts.
  - Regularly audit user privileges.
**What I found:** The leak needed no malware and no outside attacker — an over-broad share plus a human slip was enough. The folder stayed open after the meeting, and the wrong link did the rest.
**What I'd do in a real SOC:** Audit standing access, not just incident access — the share that stays open after the meeting is the vulnerability. Auto-revocation and privilege audits are the controls that would have stopped this one.

## 11b. Access Controls Worksheet — BLANK

**Status:** The file as received contains only the title "Access controls worksheet" and a horizontal rule. There is no content — no questions answered, no tables, no text. Verified by reading the file (converted PDF and preview image).

**What this means:** Nothing from this worksheet is written up here, because there is nothing to write up. It is listed so the count stays honest: 22 worksheets received, 21 with content, 1 blank.

**What to supply (Donovan's choice):** If you have a completed version of this worksheet, send it and I will write it up. Otherwise, leave this entry as-is — a blank worksheet is not a gap in the portfolio, it is just a blank worksheet.
