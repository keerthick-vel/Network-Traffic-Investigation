# Case 01 – Normal Web Browsing Investigation

## Objective

The objective of this investigation was to analyze normal network traffic generated during web browsing using Wireshark and understand the communication between the client and external servers.

---

# Environment

| Item | Value |
|------|------|
| Operating System | Kali Linux |
| Interface | eth0 |
| Tool Used | Wireshark 4.6.6 |
| Capture File | Case01_Normal_Browsing.pcapng |

---

# Investigation Activities

The following activities were performed while capturing the traffic.

- Opened Firefox
- Visited websites including YouTube and Google services
- Executed ping command
- Captured network packets using Wireshark

---

# Packet Statistics

| Item | Value |
|------|------|
| Total Packets | 14,977 |
| Dominant Protocol | QUIC |
| Primary IP Version | IPv6 |

---

# Protocol Analysis

## IPv6

Approximately 92.6% of the captured traffic used IPv6, indicating that the network primarily communicates over IPv6.

---

## QUIC

- Approximately 10,662 packets
- Around 71.2% of total traffic

Most web traffic was transported using QUIC, which is the transport protocol used by HTTP/3.

This indicates that modern web applications were accessed.

---

## TCP

Approximately 4,048 TCP packets were observed.

TCP traffic contained:

- SYN
- ACK
- FIN
- Retransmissions

These are normal during connection establishment and termination.

No abnormal TCP behavior was identified.

---

## DNS

Approximately 237 DNS packets were captured.

Observed domain lookups included:

- www.youtube.com
- fonts.googleapis.com
- accounts.google.com
- i.ytimg.com
- pki.goog

Google DNS server (8.8.8.8) responded successfully to the DNS queries.

No suspicious domains were identified.

---

## TLS

TLS 1.2 and TLS 1.3 encrypted communications were observed.

TLS traffic included:

- Client Hello
- Application Data
- Change Cipher Spec

Encrypted communication indicates secure HTTPS sessions.

---

## HTTP

Very little HTTP traffic was observed.

The captured HTTP packets were primarily related to OCSP (Online Certificate Status Protocol), which is used to validate SSL/TLS certificates.

No insecure web browsing activity was detected.

---

## ICMPv6

ICMPv6 packets included:

- Echo Request
- Echo Reply
- Neighbor Solicitation
- Neighbor Advertisement

The Echo Request and Reply packets correspond to the ping command executed during the capture.

Neighbor Discovery messages are normal IPv6 network operations.

---

# Findings

- Network traffic was primarily IPv6.
- QUIC generated the highest amount of traffic.
- DNS resolution was successful using Google DNS.
- HTTPS traffic was encrypted using TLS.
- No suspicious domains were observed.
- No evidence of malware communication.
- No port scanning activity detected.
- No abnormal DNS behavior.
- No suspicious TCP sessions.

---

# Indicators of Compromise (IOC)

No Indicators of Compromise were identified during this investigation.

---

# Conclusion

The captured network traffic represents normal web browsing behavior.

Most communication occurred over HTTP/3 (QUIC), while encrypted HTTPS sessions used TLS 1.2 and TLS 1.3.

DNS queries successfully resolved legitimate domains such as YouTube and Google services.

Overall, no malicious or suspicious network activity was identified during this packet capture.

---

# Evidence

- screenshots/protocol-hierarchy.png
- screenshots/endpoints.png
- screenshots/conversations.png
- screenshots/dns-filter.png
- screenshots/quic-filter.png
- screenshots/tls-filter.png
