# Trinidad–Canada Estate Executor App — Specification & Feature Breakdown

> [!IMPORTANT]
> **Scope & Disclaimer:** This application is an organizational readiness, document-management, and workflow-tracking tool tailored for a **Canadian-resident executor (dual Canadian / Trinidad & Tobago citizen)** preparing for and administering a **multi-property estate in Trinidad & Tobago** with a large group of heirs. All legal and tax flags act as proactive preparation prompts for qualified T&T legal counsel and a Canadian cross-border CPA—not legal or tax advice.

---

## 1. Product Vision & Inspiration

The app combines the strongest patterns from established North American executor tools and adapts them specifically to **Trinidad & Tobago estate administration from Canada**:

| Inspiration | Pattern Adopted | Canada → Trinidad Adaptation |
|---|---|---|
| **Peacefully** | Dual-mode lifecycle (**Prepare Ahead** + **Active Administration**) | Seamless switch from living-parent readiness to post-passing execution without re-entering data |
| **Trustworthy / Everplans** | Categorized **Family Document Vault** with physical-location tracking & gap alerts | Tracks wet-ink **Original Will**, **Old Law Deeds** vs. **RPO Certificates of Title**, survey plans, Valuation Division **PINs**, and **Canadian Apostilles** |
| **Empathy** | Calm **First 72 Hours** action plan for high-stress moments | Immediate **Travel-to-Trinidad Scramble** checklist, Registrar General Death Certificates, securing properties, and engaging a T&T Attorney-at-Law |
| **ClearEstate** | Guided probate milestones & estate accounting ledger | Tailored to T&T's *Wills and Probate Act (Chap. 9:03)* (Form 22 local-assets-only inventory, *Gazette* notices, Grant of Probate, Deeds of Assent) + **TTD/CAD** tracking |
| **Estateably** | Structured asset-to-beneficiary mapping & distribution accounting | Built to handle **multiple Trinidad properties** and a **large number of heirs**, including *Foreign Investment Act* citizenship checks |

---

## 2. System & Security Architecture

```mermaid
flowchart LR
    UI["Dual-Mode Executor App (React / Web)"]
    Engine["Readiness Consultant & Alert Engine"]
    Adapter["Pluggable Storage Interface"]
    Local["MVP: Local-First Encrypted Store (IndexedDB + AES-GCM Backup)"]
    Drive["Document Vault Option: Private Google Drive Folder"]
    Cloud["Future v2 Option: Encrypted Cloud DB + Auth (Supabase / Postgres)"]
    Repo["GitHub Repository (Source Code Only — Zero Estate Data)"]

    UI --> Engine
    UI --> Adapter
    Adapter --> Local
    Adapter -.-> Drive
    Adapter -.-> Cloud
    Repo -.-> UI
```

### Core Privacy & Security Principles
1. **Strict Code/Data Separation:** The GitHub repository holds **only application code and generic templates**—never names, deeds, PINs, account numbers, or scanned PDFs.
2. **Pluggable Storage Layer:** Every module reads/writes through a clean storage interface so Version 1 works immediately with **local-first encrypted storage + password-protected backup export** (free, zero third-party cloud lock-in), while allowing seamless migration later to **Google Drive** (for scanned files) or an encrypted managed database (e.g., Supabase with Row-Level Security) when multi-device sync is needed.
3. **Travel-Ready Access:** Designed to work offline or over mobile connections when travelling to Trinidad, with printable/PDF "Travel Binder" exports of key checklists, contacts, and property summaries.

---

## 3. Dual-Mode Feature Breakdown

### Mode A: Prepare Ahead (Readiness Consultant)
*Active while her father is living and information is accessible.*

1. **Readiness Dashboard & "Look Around Corners" Score**
   - Percentage readiness across five pillars: **Will & Authority**, **Properties & Deeds**, **Heir Clarity**, **Document Vault**, and **Cross-Border Prep**.
   - Surfaces top actionable gaps (e.g., *"3 properties missing physical deed location"*, *"2 non-T&T heirs mapped to land—verify acreage/FIA rule"*, *"T&T passport expires in 5 months"*).
2. **Will & Execution Readiness Audit**
   - Records exact physical location of the **original wet-ink Will** (and any codicils), drafting attorney, witness names/contact details (critical if an affidavit of due execution is ever needed), and whether an alternate or co-executor is named.
3. **Dual-Citizen Executor Readiness**
   - Tracks validity and renewal reminders for your wife's **T&T Passport**, **T&T National ID**, **T&T BIR Number**, and **Canadian Passport**, plus notes on what can be signed in person in Trinidad vs. notarized + **Canadian Apostille** from Canada.
4. **Local Professional & Emergency Roster (Pre-Vetted)**
   - Structured directory to vet and store contacts *before* a crisis: **T&T Attorney-at-Law** (probate & conveyancing), **Licensed Valuation Surveyor** (for date-of-death valuations), **Canadian Cross-Border CPA**, **Local Property Caretaker / Point Person**, Banks/Credit Unions, and Insurance Brokers.
5. **Pre-Need Ownership & Clarity Review**
   - Flags potential estate friction while her father can still clarify or fix it (e.g., missing original deeds, un-updated property tax / Valuation Division returns, ambiguous wording in how multiple heirs share a parcel, or undocumented informal tenants).

---

### Mode B: Active Administration (Emergency & T&T Probate Playbook)
*Dormant during preparation; activates with one switch when needed without losing any pre-collected data.*

#### Phase 1: First 72 Hours & Travel-to-Trinidad Scramble
- **Emergency Travel & Arrival Kit:** Flights, accommodation, T&T SIM/roaming, cash/TTD access, carrying T&T passport/ID, and auto-generating a **"Trinidad Travel Binder"** (summary of will location, attorney contacts, property addresses, and key account references).
- **Immediate Legal & Vital Steps:** Funeral arrangements, ordering multiple certified copies of the **Death Certificate** from the **Registrar General's Department**, securing vacant properties and confirming property insurance remains valid, notifying rental tenants/property managers, and initiating engagement with the **T&T Attorney-at-Law**.

#### Phase 2: T&T Probate & Court Workflow (*Wills and Probate Act, Chap. 9:03*)
- **Mandatory Attorney Gate:** Flags that estates over **TT\$4,800** must be filed through a T&T Attorney-at-Law at the **Supreme Court Probate Registry**.
- **Pre-Filing Package Tracker:**
  - Original Will & Death Certificate (+ marriage/birth certificates where required).
  - **Form 22 Inventory (T&T Assets Only):** Automatically filters the Property & Asset Register to **Trinidad & Tobago assets only**, warning against including non-T&T assets on the local Supreme Court inventory.
  - **Bank/Credit Union & Share Certificates of Value** + **Licensed Real Property Valuations** (as of Date of Death).
  - **Executor's Affidavit** (signed in T&T before a Commissioner of Affidavits, or signed in Canada with Notarization + Canadian Apostille).
- **Court & Statutory Milestones:**
  - Filing & stamp duties paid → Registrar's **Newspaper & *Trinidad and Tobago Gazette* Advertisements** (published twice, one week apart) → Objection waiting window → **Grant of Probate** issued and sealed.
- **Post-Grant Estate Settlement:**
  - Collecting bank balances, paying debts/funeral/legal/property expenses, filing final **Board of Inland Revenue (BIR)** income tax returns (and estate returns if income is earned during administration), and completing per-property **Deeds of Assent** (or **Memorandum of Transfer** under RPO) at the Deeds Registry, along with **WASA** and property tax clearances.

#### Phase 3: Cross-Border Logistics & Organization Handoff Tracker
- **Agency Status Board:** Track open requests, reference numbers, fees, and turnaround times with:
  - Supreme Court Probate Registry
  - Registrar General's Department (Death Certificates & Deeds Registry)
  - Board of Inland Revenue (BIR / Inland Revenue Division)
  - Valuation Division (PINs & ownership updates)
  - WASA, T&TEC, Banks, Credit Unions & Insurers
- **Canada ↔ Trinidad Document Transit Tracker:** Tracks every document requiring **Canadian Notary → Provincial/Global Affairs Canada Apostille → International Courier (tracking #) → Confirmed Receipt by T&T Attorney**.

---

## 4. Core Shared Modules (Available in Both Modes)

### 1. Multi-Property & Estate Asset Register
Purpose-built for an estate with **multiple Trinidad properties** plus other holdings:
- **Trinidad Real Estate Card (per property):**
  - Property nickname, street address, ward/region, island (**Trinidad vs. Tobago**), and approximate acreage.
  - **Title System:** *Old Law / Common Law Deed* vs. *Real Property Act (RPO) Certificate of Title*.
  - **Deed / Volume & Folio Number**, physical location of the original title deed, and whether a **Survey Plan** exists.
  - **Municipal & Tax Identifiers:** **Valuation Division PIN**, Property Tax Assessment status, **WASA** account #, **T&TEC** account #, and home/land insurance policy.
  - **Occupancy & Cash Flow:** Owner-occupied, vacant, or tenanted (tenant contact, monthly rent in TTD, lease expiry), plus any mortgage/encumbrance.
  - **Valuations:** Pre-planning estimate vs. **Formal Date-of-Death FMV (TTD & CAD)** — explicitly flagged as **Canadian CRA Adjusted Cost Base (ACB)** proof for Canadian-resident heirs.
  - **Transfer Status:** Pending Grant → Clearance (WASA/Tax) → Deed of Assent Drafted → Registered.
- **Financial & Personal Assets:** Bank accounts, credit unions, UTC/mutual funds, shares, pensions/life insurance (noting named beneficiaries that bypass probate vs. estate assets), vehicles, and notable personal belongings.
- **Jurisdiction Tag:** `Trinidad & Tobago` (included in Form 22 Inventory) vs. `Outside T&T` (tracked separately).

### 2. Heir Directory & Bequest Map ("Who Gets What")
Purpose-built to bring clarity to a **very large number of heirs**:
- **Heir Profile:** Full legal name (matching ID), relationship, country of residence, **Citizenship Status** (`T&T Citizen`, `CARICOM Citizen`, `Foreign National`), primary contact (Email, Phone, **WhatsApp**), and ID/verification status.
- **Interactive Bequest Matrix:** Maps every property, account, percentage share of residue, or specific personal item to its intended heir(s).
- **Automated Friction & Compliance Flags:**
  - **Foreign Investment Act (FIA) Alert:** Flags any `Foreign National` heir mapped to >1 acre residential land in Trinidad, >5 acres commercial land, or **any land in Tobago** (requiring a Ministry of Finance licence).
  - **Co-Ownership Complexity Alert:** Highlights properties left jointly to multiple heirs (e.g., 4+ co-owners on one parcel) so her father or attorney can review buyout/sale-vs-transfer language in advance.
  - **Unmapped Asset / Orphaned Bequest Check:** Flags properties not yet mapped to any heir, or residue percentages that don't sum to 100%.

### 3. Secure Document Vault
- **Structured Categories:**
  1. Will, Codicils & Executor Authority
  2. Property Deeds, RPO Certificates & Survey Plans *(auto-linked to each property)*
  3. Valuations, PINs, WASA & Property Tax Receipts
  4. Vital Records & IDs (Father's ID/BIR, Wife's CA & T&T Passports/IDs, Heir IDs)
  5. Financial, Bank, Insurance & Debt Statements
  6. Cross-Border Tax & Apostille / Courier Records
- **Dual-State Tracking per Document:** Tracks **Digital Copy** (uploaded/linked file + scan date) AND **Physical Original Location** (e.g., *"Father's safe in San Fernando"*, *"Attorney's vault in Port of Spain"*).
- **Missing-Document Gap Detector:** Automatically highlights required documents missing for any logged property or probate step.

### 4. Dual-Currency Estate Accounting & Expense Ledger (TTD / CAD)
- Logs estate inflows (rental income, dividends, account closures) and outflows (funeral, T&T legal fees, valuations, WASA/property tax, executor travel/accommodation, courier/apostille fees).
- **Income vs. Capital Tagging:** Separates pre-death capital from post-death estate income (critical for Canadian CRA reporting and beneficiary accounting).
- **FX Conversion Reference:** Stores amount in original currency (TTD or CAD), exchange rate on transaction date, and CAD equivalent for executor reimbursement and transparent heir accounting.

### 5. Cross-Border Tax & Legal Watchlist ("Look Around Corners" Engine)
Rule-driven guidance cards embedded across the app (always framed as checkpoints for a T&T attorney or Canadian CPA):
1. **CRA Estate / Trust Residency (Executor in Canada):** Flags that central management and control of a foreign estate from Canada can cause CRA to view the estate as a Canadian-resident trust (potential **T3 Trust Return** obligations) — prompt to review with a cross-border CPA *before* administration begins.
2. **Canadian Heirs & Date-of-Death Valuations (ACB Proof):** Canada has no inheritance tax, so Canadian heirs inherit foreign real estate at **Fair Market Value on date of death**; the app tracks licensed T&T valuations to defend that cost base on future sales.
3. **CRA Form T1135 (Foreign Property > CAD \$100,000):** Alerts Canadian-resident heirs if inherited T&T rental or investment properties (non-personal-use) push their specified foreign property cost over CAD \$100,000.
4. **CRA Form T1142 / Foreign Rental Income:** Flags reporting obligations for distributions from a non-resident estate/trust or ongoing Trinidad rental income earned by Canadian residents.
5. **T&T *Foreign Investment Act* Check:** Evaluates citizenship + island + acreage for every land-inheriting heir (noting your wife's own exemption as a T&T citizen).
6. **T&T Mandatory Attorney & Local-Assets-Only Rules:** Enforces the >TT\$4,800 attorney rule and keeps foreign assets out of the Form 22 Supreme Court inventory.

---

## 5. Backlog (Version 2+)

1. **Heir Communication & Notification Hub**
   - Milestone update templates (e.g., *Probate Filed*, *Gazette Notice Published*, *Grant Issued*, *Property Valuation Completed*, *Distribution Schedule Ready*).
   - Audience filtering (all heirs vs. heirs tied to a specific property) with **WhatsApp-ready / Email-ready** message drafts.
   - **Timestamped Communication Audit Log** archiving every notice sent, channel used, and acknowledgments/releases received—protecting the executor against disputes.
2. **Scoped Collaboration & Access Roles**
   - Optional view-only or folder-scoped sharing for a **T&T Attorney-at-Law** or trusted local helper (e.g., access to Property Deeds & Form 22 Inventory without exposing private family notes).
3. **Cloud Sync & Auth Upgrade**
   - Swap the local storage adapter to an encrypted cloud backend (e.g., Supabase Postgres + Auth + encrypted object storage, or Google Drive API sync) for multi-device access across Canada and Trinidad.

---

## 6. Core Data Model (TypeScript Schema Outline)

```typescript
interface EstateProfile {
  testatorName: string;
  executorName: string;
  executorCitizenships: ('CA' | 'TT')[];
  executorResidenceCountry: string;
  mode: 'prepare_ahead' | 'active_admin';
  willLocation: string;
  willSignedDate?: string;
  ttAttorneyContactId?: string;
  defaultFxRateTtdToCad: number;
}

interface Property {
  id: string;
  name: string;
  address: string;
  island: 'Trinidad' | 'Tobago';
  acreage?: number;
  useType: 'residential' | 'rental' | 'commercial' | 'vacant_land';
  titleType: 'old_law_deed' | 'rpo_certificate' | 'leasehold' | 'unknown';
  deedOrFolioNumber?: string;
  originalDeedLocation?: string;
  hasSurveyPlan: boolean;
  valuationPin?: string;
  wasaAccount?: string;
  ttecAccount?: string;
  propertyTaxStatus: 'current' | 'arrears' | 'unassessed' | 'unknown';
  hasTenants: boolean;
  monthlyRentTtd?: number;
  mortgageBalanceTtd?: number;
  estimatedValueTtd?: number;
  dateOfDeathFmvTtd?: number;
  dateOfDeathValuationDocId?: string; // CRA ACB proof
  assentStatus: 'pre_need' | 'pending_grant' | 'clearances' | 'drafted' | 'registered';
}

interface Heir {
  id: string;
  fullLegalName: string;
  relationship: string;
  countryOfResidence: string;
  citizenship: 'TT' | 'CARICOM' | 'Foreign';
  email?: string;
  phone?: string;
  prefersWhatsApp: boolean;
  idVerified: boolean;
  notes?: string;
}

interface BequestAllocation {
  id: string;
  assetType: 'property' | 'financial_asset' | 'personal_item' | 'residue';
  assetId?: string;
  heirId: string;
  sharePercent?: number;
  conditions?: string;
  distributionStatus: 'planned' | 'in_progress' | 'distributed' | 'release_signed';
}

interface DocumentRecord {
  id: string;
  title: string;
  category: 'will' | 'property_deed' | 'valuation_tax' | 'vital_id' | 'financial' | 'apostille_court';
  linkedPropertyId?: string;
  linkedHeirId?: string;
  physicalOriginalLocation?: string;
  digitalStatus: 'missing' | 'scanned_local' | 'synced_drive';
  expiryDate?: string;
  apostilleStatus?: 'not_required' | 'needs_notary' | 'sent_for_apostille' | 'couriered' | 'received_in_tt';
}

interface ChecklistTask {
  id: string;
  mode: 'prepare_ahead' | 'first_72h' | 'tt_probate' | 'cross_border_tax' | 'post_grant';
  title: string;
  agencyOrOwner?: string;
  status: 'todo' | 'in_progress' | 'blocked' | 'done';
  priority: 'critical' | 'high' | 'normal';
  dueRule?: string;
  notes?: string;
}

interface LedgerEntry {
  id: string;
  date: string;
  type: 'income' | 'expense' | 'distribution';
  taxClassification: 'estate_capital' | 'post_death_income' | 'reimbursable_executor_expense';
  currency: 'TTD' | 'CAD';
  amount: number;
  fxRateToCad: number;
  linkedPropertyId?: string;
  description: string;
  receiptDocId?: string;
}
```

---

## 7. Phased Implementation Plan

| Phase | Deliverables | Storage |
|---|---|---|
| **v1.0 — Core Dual-Mode MVP** | Mode switcher (Prepare Ahead ↔ Active Admin), Readiness Consultant & Alert Engine, Multi-Property Register, Heir Directory & Bequest Matrix (with FIA & co-ownership flags), First-72h & T&T Probate Checklists, Document Vault (local metadata + file attachments), TTD/CAD Ledger, Printable Travel Binder | Local-First (`IndexedDB` / `localStorage`) + Password-Protected Encrypted JSON Export/Import |
| **v1.5 — Vault & Travel Polish** | Private **Google Drive** folder integration for scanned PDFs/deeds, Agency & Courier/Apostille Handoff Board, Form 22 Local-Inventory Export (PDF/CSV) | Pluggable Adapter → Google Drive Vault |
| **v2.0 — Heirs & Collaboration** | **Heir Communication & Notification Hub** (templates + audit log), optional encrypted cloud database + authentication (Supabase/Postgres), role-scoped T&T Attorney sharing | Pluggable Adapter → Encrypted Cloud DB |
