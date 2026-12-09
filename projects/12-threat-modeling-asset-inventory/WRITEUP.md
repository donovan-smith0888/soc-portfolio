# Project 12 — Threat Modeling, Asset Inventory & the Human Factor

**Worksheets covered:**
- #14 — PASTA Worksheet (`PASTA_Worksheet.pages`, 1 page)
- #9 — Home Asset Inventory Exercise (`Home_Asset_Inventory_Excercise.numbers`, 3 pages — 6 assets shown on page 1; pages 2–3 contain no additional readable content)
- #13 — Parking Lot USB Exercise (`Parking_Lot_USB_Excercise.pages`, 1 page)
- #18 — Security Organization Worksheet (`Security_Organization_Worksheet.pages`, 1 page)

**Source:** Google Cybersecurity Professional Certificate coursework. All analysis below is from the worksheets themselves.

## 12a. PASTA Worksheet — threat modeling a sneaker-company app

**Tools:** PASTA (Process for Attack Simulation and Threat Analysis), PCI DSS
**Scenario:** A sneaker company wants to develop an application that is a seamless, user-friendly connection between buyer and seller. The app will process transactions and do a lot of back-end processing in terms of authentication.
**What I did:**
- **Stage I — Define business and security objectives.** Notes on the business requirements: Will the app process transactions? Does it do a lot of back-end processing? Are there industry regulations that need to be considered? The sneaker company would like to develop the application so it can be a seamless user-friendly connection between buyer and seller. The app will process transactions and will do a lot of back-end processing in terms of authentication. The PCI DSS will need to be considered in terms of industry regulations, since the company would like buyers to have multiple payment options and the handling of user payment information.
- **Stage II — Define the technical scope.** Technologies used by the application: API, PKI, AES, SHA-256, SQL. I prioritized SQL over the others: "I think the company is using a good number of technologies to secure data. The technology I would prioritize examining over others would be SQL since a lot of back end processing involving SQL are vulnerable to SQL injection. The risks involved include the hijacking of credentials and access to the company's server by an unauthorized user."
- **Stage III — Decompose the application.** The worksheet's Stage III cell contains only a "Sample data flow diagram" link — no filled content. Marked as unfilled below.
**What I found:** The highest-risk technology is the one handling the most sensitive back-end work — SQL, because SQL injection can turn a payment app into a credential-theft path.
**What I'd do in a real SOC:** Model the threat before the incident — PASTA stages I and II are the same questions I would ask about any new app: what does it do, what regulations apply, and which technology is the attacker most likely to target.

## 12b. Home Asset Inventory Exercise — classify before you protect

**Tools:** Asset inventory, data classification (Restricted / Confidential / Internal-only / Public)
**Scenario:** Catalogue home assets with their network access, owner, location, notes, and sensitivity — and define what each sensitivity category means for access.
**What I did:** Catalogued 6 assets (shown on page 1 of the file):

| # | Asset | Network access | Owner | Location | Sensitivity |
|---|---|---|---|---|---|
| 1 | Network router | Continuous | Internet service provider (ISP) | On-premises | Confidential |
| 2 | Desktop | Occasional | Homeowner | On-premises | Restricted |
| 3 | Guest smartphone | Occasional | Friend | On and Off-premises | Internal-only |
| 4 | Printer | Occasional | Homeowner | On-premises | Confidential |
| 5 | Web Cam | Occasional | Homeowner | On-premises | Internal-only |
| 6 | Storage Device | Continuous | Homeowner | On-premises | Restricted |

Notes from the inventory: the router has a 2.4 GHz and 5 GHz connection and connects to the 5 GHz frequency; the desktop contains private information; the guest smartphone connects to the home network; the printer can store print-job information; the webcam is on the home network while the desktop is in use and can show anything in view of the lens; the storage device connects to the desktop, is connected to the home network, and stores sensitive information. Categories and access designations: Restricted — need-to-know; Confidential — limited to specific users; Internal-only — users on-premises; Public — anyone.
**What I found:** The most sensitive assets are not the ones with the most network access — the desktop and storage device are Restricted, while the continuously-connected router is Confidential. Classification, not connectivity, decides what needs the strongest protection.
**What I'd do in a real SOC:** Start an investigation from the asset inventory, not from the alert — knowing what an asset holds and who can reach it decides the severity.

## 12c. Parking Lot USB Exercise — social engineering and physical security

**Tools:** Social engineering analysis, attacker-mindset exercise, PII identification
**Scenario:** A USB device was found in a parking lot. Assess the types of information on it and how that information could be used against people or the business.
**What I did:**
- **Contents — types of information found on the device:**
  - Are there files that can contain PII? Yes, the shift schedule and new hire letter could be considered as PII depending on the amount of contact information on there. The new hire letter has the possibility of having the most PII as it could contain a lot of contact and location information on it.
  - Are there sensitive work files? Yes, the employee budget could be considered a sensitive work file.
  - Is it safe to store personal files with work files? I don't think it is ever safe to store personal files with work files, as the potential of accidents or exposure happening whether willingly or not.
- **Attacker mindset — how this information could be used against Jorge or the hospital:**
  - Could the information be used against other employees? Yes, there is a possibility that the information could be used against other employees, as a threat actor now has knowledge of when employee's shifts are and can plan accordingly.
  - Could the information be used against relatives? No, I don't think there is enough information to use against relatives. The wedding list might have the biggest potential of being compromised, but that also depends on the amount of information on there.
  - Could the information provide access to the business? I don't think there is enough information to provide access to the business. The employee budget is the only thing that could give insight into key financial decisions.
**What I found:** The drive's real value to an attacker is not system access — it is knowledge: shift patterns for planning, PII for targeting, and budget insight into the business. And the root cause is a habit, not a hack: personal and work files stored together.
**What I'd do in a real SOC:** Treat a found drive as an incident, not litter — report it, do not plug it in, and use it as a training example for why personal and work data stay separate.

## 12d. Security Organization Worksheet — interests and organizations

**Tools:** Industry research
**Scenario:** Describe your security interests, identify three security organizations with their missions, and write which organization aligns with your interests and why.
**What I did:**
- **Part 1 — security interests:** Threat Detection; Incident Response; Protecting Data, People and Assets.
- **Part 2 — three organizations:**
  - **Organization 1: The Cyber Threat Alliance (CTA)** — committed to raising the level of cybersecurity across our digital ecosystem. CTA believes identifying, reporting, and addressing hardware and software vulnerabilities is an essential component of any organization's cybersecurity program, and aims to foster an open partnership with the security researcher community.
  - **Organization 2: Center for Internet Security (CIS®)** — the Center for Internet Security, Inc. makes the connected world a safer place for people, businesses, and governments through its core competencies of collaboration and innovation. A community-driven nonprofit, responsible for the CIS Controls and CIS Benchmark, globally recognized best practices for securing IT systems and data.
  - **Organization 3: National Cybersecurity Alliance (NCA)** — a non-profit organization with a mission to create a more secure, interconnected world. It advocates for the safe use of all technology and educates everyone on how best to protect ourselves, our families, and our organizations from cybercrime.
- **Part 3 — which organization aligns with your interests and why:** heading only — no answer visible in the file (see below).
**What I found:** The interests (threat detection, incident response, protecting data/people/assets) point most directly at the hands-on, defender side of the field — the same direction as the rest of this portfolio.
**What I'd do in a real SOC:** Keep following the organizations that publish the controls I actually use — CIS Controls and Benchmark are the reference I would reach for first on a hardening question.

## Open items — not filled in, not invented

- **PASTA Stage III (#14):** the worksheet's Stage III cell contains only a "Sample data flow diagram" link. No decomposition was written. Marked as unfilled.
- **Security Organization Worksheet Part 3 (#18):** the heading "Part 3: Write out which organization aligns with your interests and why" is visible at the bottom of the page, but no answer follows it in the file. Marked as not visible / unfilled — the alignment answer is Donovan's to write, not mine to guess.
