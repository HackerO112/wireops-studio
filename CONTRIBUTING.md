# Contributing to WireOps Studio

Thank you for helping make **WireOps Studio** better!

## Core Principles
1. **100% Offline & Zero External CDNs:** Do not introduce external fonts, scripts, or CDN stylesheets into `index.html`.
2. **Zero-Login Privacy:** Never transmit user topologies or generated configurations to any third-party endpoint.
3. **Matte Industrial UI:** Keep the workspace clean, monochrome-icon driven, and emoji-free. Reserve color for real security states (Emerald, Amber, Red).

## Submitting a Pull Request
1. Fork the repo and create a descriptive branch (`git checkout -b feat/add-kafka-node`).
2. Make your edits in `index.html`.
3. Run the automated verification suite to ensure all checks pass:
   ```bash
   python3 tests/verify_app.py
   ```
4. Open a Pull Request describing what you added or fixed.
