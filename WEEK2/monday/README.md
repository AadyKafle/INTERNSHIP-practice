# Understanding HTTPS with curl

Command used:

```bash
curl -v https://example.com
```

### Observations

1. **DNS Resolution:** The domain `example.com` was resolved into IPv4 and IPv6 addresses.
2. **TCP Connection:** curl connected to the server using port 443.
3. **TLS Handshake:** TLS 1.3 was established, and the server certificate was successfully verified.
4. **Protocol Negotiation:** The server selected HTTP/2 using ALPN.
5. **HTTP Request:** curl sent a GET request for `/`, including Host, User-Agent and Accept headers.
6. **HTTP Response:** The server returned HTTP/2 status 200, indicating success.
7. **Response Headers:** The Content-Type was `text/html; charset=utf-8`, meaning the response body contained HTML.
8. **Response Body:** The server returned the HTML source of the Example Domain webpage.

### Conclusion

An HTTPS request involves DNS resolution, TCP connection establishment, TLS negotiation, and HTTP communication. HTTPS protects HTTP communication using TLS encryption.
