# TrinCan Executor — Pilot v1.0

A dual-mode (**Prepare Ahead** + **Active Administration**) estate readiness and administration pilot for a **Canadian-resident executor** managing a **multi-property estate in Trinidad & Tobago**.

> **Disclaimer:** Workflow and organizational tool only — not legal or tax advice. Always confirm probate filings with a Trinidad & Tobago Attorney-at-Law and cross-border tax obligations with a Canadian CPA.

## Core Capabilities (v1.0)
- **Dual-Mode Workspace:** Switch seamlessly between *Prepare Ahead (Readiness)* and *Active Administration (First 72 Hours & T&T Probate)* without re-entering data.
- **"Look Around Corners" Readiness Consultant:** Automatically computes readiness scores and flags missing deeds/PINs, *Foreign Investment Act* licence triggers for non-T&T heirs, co-ownership friction, CRA estate trust residency (T3), CRA Form T1135, and Date-of-Death ACB valuations.
- **Trinidad & Tobago Property & Asset Register:** Tracks *Old Law Deeds* vs. *RPO Certificates of Title*, Valuation Division PINs, WASA/T&TEC, property tax, tenants, mortgages, and Form 22 local-assets-only boundaries.
- **Heir Directory & Bequest Map:** Manages large heir networks with search/citizenship filtering and property-to-heir allocations.
- **Local Browser-Encrypted Document Vault:** Stores records in `localStorage` and attached scans in `IndexedDB`, encrypted client-side with **Web Crypto API (`AES-256-GCM` + `PBKDF2-SHA256`, 200,000 iterations)**, plus encrypted `.ttvault` export/import.
- **TTD / CAD Estate Ledger, Agency Tracker & Printable Trinidad Travel Binder.**

## Security Rule
**Never commit personal estate data, `.ttvault` backups, or scanned documents to Git.** This repository holds source code only.

## Running Locally
Open `index.html` directly in any modern browser (Chrome, Edge, Safari, Firefox), or serve locally:

```bash
npx serve .
```
