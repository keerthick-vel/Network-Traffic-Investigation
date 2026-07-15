# Indicators of Compromise (IOC)

## Case Information

**Case:** Case 06 – Malware Traffic Investigation

---

# Infected Host

```
10.2.28.88
```

---

# Internal DNS Server

```
10.2.28.2
```

---

# Suspicious External IP

```
45.131.214.85
```

---

# Suspicious Domains

```
easyas123.tech
easyas123-dc.easyas123.tech
wpad.easyas123.tech
```

---

# Suspicious URL

```
http://45.131.214.85/fakeurl.htm
```

---

# Legitimate Microsoft Services

```
events.data.microsoft.com
client.wns.windows.com
watson.events.data.microsoft.com
www.msftconnecttest.com
```

---

# Protocols Observed

- DNS
- HTTP
- TLS
- TCP
- SMB
- LDAP
- Kerberos

---

# Suspicious Activity

- Repeated HTTP POST requests
- DNS queries to suspicious domain
- External communication with 45.131.214.85
- Possible malware beaconing

---

# Recommended Actions

- Isolate the infected host.
- Block communication to 45.131.214.85.
- Investigate domain easyas123.tech.
- Scan the endpoint using antivirus/EDR tools.
- Review system logs for persistence mechanisms.
- Reset user credentials if compromise is confirmed.
- Monitor network traffic for similar Indicators of Compromise.

---

# IOC Summary

| IOC Type | Value |
|----------|-------|
| Internal Host | 10.2.28.88 |
| DNS Server | 10.2.28.2 |
| External IP | 45.131.214.85 |
| Domain | easyas123.tech |
| URL | http://45.131.214.85/fakeurl.htm |
| Protocols | DNS, HTTP, TLS, SMB, LDAP, Kerberos |
