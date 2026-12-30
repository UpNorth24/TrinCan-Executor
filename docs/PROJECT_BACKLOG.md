# TrinCan Executor — Permanent Project Backlog & Roadmap

> **Purpose:** Permanent, version-controlled backlog tracking completed milestones, pending due-diligence best-practice upgrades, and future v2 enhancements for **TrinCan Executor**.
>
> **Privacy Policy:** Because this repository is currently public for pilot GitHub Pages hosting, **never commit real family names, personal answers, deeds, Valuation PINs, or `.ttvault` backups** to this file or repository.
>
> **Source Research:** See [`docs/due_diligence_gap_analysis.md`](./due_diligence_gap_analysis.md) for the full multi-channel due-diligence audit (Top 10 YouTube videos, Reddit threads, competitor reviews, and Trinidad & Tobago legal/court findings).

---

## Completed Milestones (v1.0 – v1.7)

- [x] **v1.0–v1.2:** Core dual-mode (**Prepare Ahead** + **Active Admin**) local-first pilot, Web Crypto **AES-256-GCM + PBKDF2** browser encryption, IndexedDB file attachments, `.ttvault` backup export/import, Trinidad & Tobago flag theme, `People & Roles`, and `DESIGN.md` / `frontend-design-system` QA workflow.
- [x] **v1.3:** Calm **Focus View** default landing (`Focus View ↔ Full Dashboard`) + 6-step **Conversational Guided Interview** with **Sit-Down Guide with Father** toggle and inline optional detail expanders.
- [x] **v1.4:** **Law & Tax** Consultant tab — interactive **Deed of Gift vs. Will** Stamp Duty & Cross-Border Comparator, 8 citation-backed official briefs, and **Google NotebookLM Companion** with Zero-PII Prompt Studio + 15 verified government sources (`docs/notebooklm_source_pack.md`).
- [x] **v1.5:** **Safe Voice Hybrid** — 100% local Read-Aloud (`speechSynthesis`) on Guided Interview & Law/Tax Library + opt-in review-before-save Push-to-Talk dictation (`SpeechRecognition`) on non-sensitive note fields.
- [x] **v1.6:** **Plain-English Neophyte Layer** — Beginner's Guide, Expected Costs (8 cards), Required Conversations & Exact Formal Agency/Lawyer Scripts (6 scripts), 16-term Plain-English Estate Dictionary, and inline `?` explainer chips across all tabs.
- [x] **v1.7:** **Reports & Exports Suite** — Client-side Print-to-PDF packets (*T&T Attorney Consultation Packet*, *Canadian CPA Tax Brief*, *Emergency Travel Binder*, *Statement of Estate Account*), Excel-ready UTF-8 CSV exports (*Ledger*, *Properties & Assets*, *Heirs & Bequest Map*), and **Anonymize Names & IDs (Quote Mode)** toggle.

---

## P1 — Content-Only Best-Practice Upgrades *(Pending Stakeholder Answers)*

*Constraint: Zero new screens or UI complexity—apply strictly as text updates inside existing Playbook checklists, Plain-English Dictionary, and Law & Tax Briefs once stakeholder answers to Q1 (vacant/informally occupied T&T parcels) & Q2 (existing T&T POA or debts/mortgages) are confirmed.*

- [ ] **P1.1 — Realistic T&T Probate Registry Backlog:** Update timeline guidance from 6–18+ months to **12–36+ months** (reflecting the 14,000+ pending Probate Registry backlog reported in T&T) so interim upkeep and expectations are realistic.
- [ ] **P1.2 — 30-Day Vacant Property Insurance Warning:** Add a critical *First 72 Hours* Playbook task & Plain-English Dictionary note warning executors to notify property insurers immediately and secure a vacancy permit + dated caretaker inspection log (preventing personal liability for uninsured fire/water/vandalism loss).
- [ ] **P1.3 — T&T 16-Year Adverse Possession / Squatter & "Family Land" Risk:** Add a *Prepare Ahead* task & Law/Tax brief covering *Real Property Limitation Act (Chap. 56:03)* (16-year continuous occupation + tacking; putting written permission/licences in place for any relatives or caretakers living on family parcels).
- [ ] **P1.4 — Statutory Debt Priority & Creditor Advertising:** Add a *T&T Probate* Playbook task & Plain-English Dictionary entry explaining T&T's strict statutory debt-payment order (*Administration of Estates Act, Chap. 9:01*: Funeral/Testamentary → State/BIR → Secured → Unsecured → Heirs) and advertising for unknown creditors before any beneficiary distribution.
- [ ] **P1.5 — Witness Affidavit of Due Execution & POA-Ends-at-Death Guardrail:** Expand Step 2 & Playbook guidance to verify whether Will witnesses are reachable (or pre-sign an Affidavit of Due Execution) and clearly state that any **Power of Attorney terminates immediately upon death**.
- [ ] **P1.6 — Beneficiary Receipts & Releases (Formal Passing of Accounts):** Add a final distribution checklist step reminding the executor to pair the **Statement of Estate Account** export with signed **Beneficiary Receipts & Releases** before final payouts.
- [ ] **P1.7 — T&T NIBTT Funeral Grant (`TT$7,500`) & Local Benefits:** Add NIBTT Funeral Grant & Survivor Benefit claim item to *First 72 Hours* / *T&T Probate* Playbook.
- [ ] **P1.8 — "Soft" Practical Pre-Need Prompts (Optional Checklist Items):**
  - Funeral wishes, draft obituary notes, and "People to Notify" list.
  - Non-binding **Letter of Wishes** for furniture / personal belongings / heirlooms + house clean-out responsibility.
  - Digital accounts & Legacy Contacts (Google Inactive Account Manager, Apple/Facebook Legacy Contacts) + recurring T&T utility autopays (`T&TEC`, `WASA`, `Flow`/`Digicel`).
  - CRA **Foreign Tax Credits** & proportional shared-heir **Form T1135** math note.

---

## P2 — Security & Hosting Transition *(Before Storing Real Production Estate Data)*

- [ ] **P2.1 — Move Hosting Off Public Repo:** Once pilot testing with family is finished and real estate records are entered long-term, switch `UpNorth24/TrinCan-Executor` back to **Private** and deploy via free **Cloudflare Pages** or **Vercel** (or run locally from a saved HTML copy).
- [ ] **P2.2 — Multi-Device Sync Strategy:** Evaluate whether encrypted `.ttvault` file transfers remain sufficient or whether a dedicated encrypted cloud backend is warranted later.

---

## P3 — v2 Future Feature Backlog *(Explicitly Deferred to Keep v1 Simple)*

- [ ] **P3.1 — Stakeholder / Heir Communication & Notification Log:** Track milestone updates sent to heirs (WhatsApp/email archive) to build transparency and reduce distrust/burnout during multi-year T&T probate.
- [ ] **P3.2 — Local Voice Settings Panel (Optional):** Installed OS voice/accent picker (`en-TT` / `en-CA` / `en-GB`), speaking speed slider, and optional auto-read toggle for *Sit-Down with Father*.
- [ ] **P3.3 — Official Gemini Notebook API Check:** Re-evaluate Google's Gemini Notebook API only if Google adds an official query/chat endpoint in the future.
