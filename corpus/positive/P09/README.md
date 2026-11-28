# P09 - Static IV reused across AES-GCM calls

- **Kind:** positive
- **Tier:** obvious
- **Family:** symmetric
- **Expected finding:** Nonce reuse - catastrophic for GCM
- **Implemented:** no

Add the minimal source file that exhibits this pattern, then set
`implemented: true` in `corpus/manifest.json`.
