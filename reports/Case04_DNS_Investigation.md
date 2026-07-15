# Case 04 – DNS Investigation

## Objective

The objective of this investigation was to analyze DNS traffic generated during normal web browsing and command-line DNS lookups using Wireshark.

---

# Environment

| Item | Value |
|------|------|
| Operating System | Kali Linux |
| Tool | Wireshark 4.6.6 |
| Interface | eth0 |
| Capture File | Case04_DNS_Investigation.pcapng |

---

# Activities Performed

The following actions were performed:

- Browsed multiple websites
- Executed nslookup commands
- Executed dig commands
- Captured DNS traffic using Wireshark

---

# DNS Analysis

## DNS Queries

Display Filter

```text
dns.flags.response == 0
```

Observed DNS queries included domains such as:

- github.com
- wikipedia.org
- google.com
- openai.com

DNS queries were sent from the Kali Linux machine to the configured DNS server.

---

## DNS Responses

Display Filter

```text
dns.flags.response == 1
```

DNS responses successfully returned IP addresses for the requested domains.

Both IPv4 (A records) and IPv6 (AAAA records) responses were observed.

---

## DNS Record Types

Observed record types included:

- A Record
- AAAA Record
- HTTPS Record (where supported)

These records allow clients to connect to the requested services.

---

## DNS Server

The configured DNS server successfully resolved all requested domains.

No DNS failures were observed during this investigation.

---

# Findings

- DNS communication occurred normally.
- Queries and responses matched expected browsing activity.
- Legitimate domains were resolved successfully.
- No suspicious domains were identified.
- No excessive DNS requests were observed.
- No DNS tunneling indicators were detected.

---

# Indicators of Compromise (IOC)

No Indicators of Compromise were identified.

---

# Conclusion

The DNS traffic captured during this investigation represents normal network behavior.

The client successfully resolved legitimate domains using the configured DNS server, and both IPv4 and IPv6 DNS records were returned where available.

No suspicious or malicious DNS activity was identified.

---

# Evidence

- screenshots/case04-dns.png
- screenshots/case04-queries.png
- screenshots/case04-responses.png
- screenshots/case04-endpoints.png
