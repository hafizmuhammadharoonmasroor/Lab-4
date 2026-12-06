## Lab 04: Four-Peer UDP Broadcast on Linux Loopback

### Overview
Runs four local UDP peers (`127.0.0.1`) arranged in a ring (`0 -> 1 -> 2 -> 3 -> 0`) that validate SHA-256 payload digests, deduplicate messages using a `seen` set, and reject tampered payloads.

### Commands to Run
```bash
cd Lab_04_Four_Peer_UDP_Broadcast
python3 solution.py
python3 solution.py --tamper
```

### Viva Questions & Answers
1. **Does broadcasting create an accepted block?**  
   No. Broadcasting only propagates messages across peers; block acceptance requires validation and consensus rules.
2. **Why maintain a `seen`-message set?**  
   To prevent duplicate processing and stop infinite forwarding loops around the peer ring.
3. **Why does a checksum/hash not authenticate the sender?**  
   Any sender can compute an unkeyed SHA-256 hash for a fabricated payload; authentication requires cryptographic signatures.
