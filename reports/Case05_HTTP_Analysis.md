# Case 05 – HTTP Traffic Analysis

## Objective

The objective of this investigation was to analyze HTTP traffic using Wireshark and understand how web requests, responses, cookies, and HTTP methods are transmitted over an unencrypted connection.

---

# Environment

| Item | Value |
|------|------|
| Operating System | Kali Linux |
| Tool | Wireshark 4.6.6 |
| Interface | eth0 |
| Capture File | Case05_HTTP_Analysis.pcapng |
| Target Website | testphp.vulnweb.com |

---

# Activities Performed

The following activities were performed:

- Accessed the vulnerable test website
- Browsed multiple pages
- Submitted the login form
- Generated HTTP requests using the browser
- Captured network traffic using Wireshark

---

# HTTP Request Analysis

Display Filter

```text
http.request
```

Observed HTTP methods:

- GET
- POST

Example requests:

```
GET /
GET /login.jsp
GET /style.css
GET /images/logo.gif

POST /doLogin
```

The POST request submitted form data using:

```
application/x-www-form-urlencoded
```

---

# HTTP Response Analysis

Display Filter

```text
http.response
```

Observed status codes:

- 200 OK
- 302 Found
- 404 Not Found

Explanation:

- 200 OK indicates successful responses.
- 302 Found indicates HTTP redirection.
- 404 Not Found indicates the requested resource does not exist.

---

# HTTP Headers

The captured HTTP requests contained several headers, including:

- Host
- User-Agent
- Accept
- Connection

These headers provide information about the client and the requested resource.

---

# Cookies

Display Filter

```text
http.cookie
```

Cookies were observed in the HTTP requests.

Cookies are used by web applications to maintain user sessions and authentication state.

Since HTTP traffic is not encrypted, cookies can be viewed by anyone monitoring the network.

---

# Security Observation

The traffic was transmitted using HTTP instead of HTTPS.

This means the following information can potentially be viewed in plaintext:

- URLs
- HTTP headers
- Cookies
- Form submissions (if not otherwise protected)

This demonstrates why HTTPS is essential for protecting sensitive information.

---

# Findings

- HTTP GET requests observed.
- HTTP POST requests observed.
- Multiple HTTP status codes identified.
- Cookies transmitted in plaintext.
- Browser headers visible.
- Login form submission detected.
- No HTTP Basic Authentication header observed.

---

# Indicators of Compromise (IOC)

No malicious activity was identified.

The captured traffic represents normal web browsing to a controlled test website.

---

# Conclusion

The investigation successfully analyzed HTTP traffic generated during browsing and form submission.

HTTP requests, responses, headers, cookies, and status codes were clearly visible because the traffic was unencrypted.

This case highlights the importance of HTTPS in protecting web communications against network interception.

---

# Evidence

- screenshots/case05-http.png
- screenshots/case05-request.png
- screenshots/case05-response.png
- screenshots/case05-cookie.png
