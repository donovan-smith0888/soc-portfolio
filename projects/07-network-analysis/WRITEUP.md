# Project 7 — Network Traffic Analysis

**Worksheets covered:**
- #6 — Cybersecurity Incident Report: Network Traffic Analysis (`Cybersecurity_Incident_Report.pages`, 1 page)
- #7 — Cybersecurity Incident Report: network attack SYN (`Cybersecurity_Incident_Report_network_attack_SYN.pages`, 1 page)
- #20 — TCPDump Traffic Log Practice (`TCPDump_Traffic_Log_Practice.pages`, 2 pages)

**Source:** Google Cybersecurity Professional Certificate coursework. All log details, times, and conclusions below are from the worksheets themselves.

## 7a. Network Traffic Analysis — DNS / ICMP, UDP port 53 unreachable

**Tools:** tcpdump, DNS, ICMP, UDP
**Scenario:** Customers of a client company reported they were unable to access the client company website and saw the error message "destination port unreachable" after waiting for the page to load. The IT department confirmed the error, then loaded the network analyzer tool tcpdump and received the accompanying log.
**What I did:**
- **Part 1 — summary of the problem in the DNS and ICMP traffic log:** The UDP protocol reveals that port 53 is unreachable when attempting to connect to the client company website "www.yummyrecipesforme.com". This is based on the network analysis, which shows that the ICMP echo reply returned the error message: udp port 53 unreachable, length 320. The port noted in the error message is used for TCP and UDP communications. The most likely issue is: the DNS server is unable to reach the receiving DNS port.
- **Part 2 — analysis and at least one cause:** Time incident occurred: 1:24 p.m., 32.192571 seconds. How the IT team became aware: several customers reported they were unable to access the website and saw "destination port unreachable". Actions taken: the IT department first attempted to connect to the website and confirmed the error, then loaded tcpdump and received the log. Key findings: the plus sign after the query identification number indicates there are flags associated with the UDP message; the "A?" indicates a flag associated with the DNS request mapping a domain name to an IP address. Likely cause: the DNS server was unable to identify an IP address for the domain name requested and/or the receiving end DNS port might have shut down by too many requests.
**What I found:** A DNS failure, not a website outage — the site was up, but the DNS server could not resolve it or reach the receiving DNS port.
**What I'd do in a real SOC:** Check DNS resolution before assuming the web server is down — "destination port unreachable" on port 53 points at DNS, and the tcpdump log proves it.

## 7b. Network attack — Direct DoS SYN Flood

**Tools:** TCP 3-way handshake (SYN / SYN-ACK / ACK), log analysis
**Scenario:** A website's connection is timing out. Determine what type of attack may have caused the network interruption.
**What I did:**
- **Section 1 — identify the attack:** One potential explanation for the website's connection timeout error is: a malicious actor has intercepted a TCP/IP request connection and is now flooding the network with SYN packet requests. The logs show the web server begins processing SYN requests normally from employee website visitors, then starts to receive an abnormal number of SYN requests from an unfamiliar IP address until the same requests are appearing more frequently. The server then begins to send out failed communication errors to legitimate employee website visitors. This event could be: a direct DoS SYN flood attack.
- **Section 2 — how the attack makes the website malfunction:** When website visitors try to establish a connection with the web server, a three-way handshake occurs using the TCP protocol: (1) the SYN packet is the initial request from an employee visitor trying to connect to a web page hosted on the web server; (2) the SYN, ACK packet is the web server's response to the visitor's request agreeing to the connection; (3) the ACK packet is the visitor's machine acknowledging the permission to connect. When a malicious actor sends a large number of SYN packets all at once, it overwhelms the server and causes it to shut down and stop taking any new connection requests. The logs indicated the web server struggling to keep up with the large number of SYN requests coming in rapidly until it starts sending failed communication requests.
**What I found:** The signature is the shift from normal SYN traffic to an abnormal volume from an unfamiliar IP, followed by failed communications to legitimate visitors. The handshake itself is the weapon: half-open connections pile up until the server stops accepting new ones.
**What I'd do in a real SOC:** Flag the unfamiliar source IP and the SYN rate, then escalate for SYN cookies or rate limiting — a Tier 1 analyst's job is to recognize the pattern and get it to the right team fast.

## 7c. TCPDump Traffic Log Practice — reading the raw log

**Tools:** tcpdump, DNS, TCP, HTTP
**Scenario:** Practice reading a tcpdump traffic log for the yummyrecipesforme.com scenario — the same scenario as the Security Incident Report in Project 6.
**What I did:** Read the log line by line:
- DNS lookup: `14:18:32.192571 IP your.machine.52444 > dns.google.domain: 35084+ A? yummyrecipesforme.com. (24)` — answered `A 203.0.113.22`.
- TCP handshake with yummyrecipesforme.com: SYN, then SYN-ACK, then ACK, then `HTTP: GET / HTTP/1.1`, followed by a lot of traffic on port 80.
- Second DNS lookup: `14:20:32.192571 ... 21899+ A? greatrecipesforme.com. (24)` — answered `A 192.0.2.17`.
- Second handshake and GET with greatrecipesforme.com, again with a lot of port 80 traffic.
**What I found:** Two separate DNS resolutions and handshakes, minutes apart, to two different domains and IPs — first yummyrecipesforme.com (203.0.113.22), then greatrecipesforme.com (192.0.2.17). That is the redirect from Project 6's incident report, visible in the raw log: the browser asked for one site and ended up talking to another.
**What I'd do in a real SOC:** When a user reports "the site looks wrong," pull the DNS resolutions first — a second, unexpected domain in the log is the fastest proof of a redirect.

## Notes

- All IPs and domains in this project are the fictional values from the coursework (203.0.113.22 and 192.0.2.17 are TEST-NET documentation ranges). No real indicators are claimed.
