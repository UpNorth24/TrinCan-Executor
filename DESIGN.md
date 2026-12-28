# DESIGN.md — TrinCan Executor Design System & Token Specification

> **Purpose:** Single source of truth for layout, visual hierarchy, color tokens, 4px spacing, typography, component sizing, and responsive behavior for **TrinCan Executor** (Canada ↔ Trinidad & Tobago Estate Readiness & Administration App). Every UI change must read and comply with this file, then pass multi-viewport visual verification (Desktop, Tablet, Mobile).

---

## 1. Design System Selection (4-Guideline Analysis)

We evaluated four authoritative design systems against **TrinCan Executor**'s product positioning (high-stakes family estate planning & probate execution), target users (a Canadian-resident wife & husband working calmly ahead of time on desktop and urgently on mobile during travel to Trinidad), and tech stack (single-file zero-build HTML + Tailwind + Web Crypto local vault):

| Design System | Core Strength Evaluated | Role in TrinCan Executor |
|---|---|---|
| **01 · Apple Human Interface Guidelines (HIG)** | Clarity, deference, calm spatial hierarchy, generous breathing room, `44px` mobile touch ergonomics | **Primary System** — sets the emotional tone (calm, trustworthy, uncluttered during bereavement/travel), typography hierarchy, generous whitespace, and mobile ergonomics |
| **02 · Google Material Design 3 (M3)** | Window-size responsive breakpoints, tonal surface elevation ladder, accessible color roles | **Responsive & Surface Layer** — governs Compact (`<600px`), Medium (`600–1023px`), and Expanded (`>=1024px`) layout adaptation and tonal container hierarchy |
| **03 · Microsoft Fluent 2** | Strict `4px` spatial grid, crisp elevation shadows, clear `rest / hover / pressed / focus / disabled` component states | **Spacing & Interaction Layer** — enforces `4px` spacing multiples, consistent control heights, and unmistakable keyboard/touch interaction states |
| **04 · IBM Carbon Design System** | Complex data displays, structured tables, tabular numerals, unambiguous alert severities | **Data-Display Layer** — governs the Multi-Property Register, Large Heir Bequest Matrix, Document Vault metadata, and TTD/CAD Financial Ledger |

### Product Visual Philosophy — *"Calm Fiduciary Clarity"*
- **Deference over decoration:** Content (deeds, PINs, heirs, alerts, checklists) is the hero; chrome stays quiet.
- **Trinidad & Tobago identity with restraint:** National flag colors — Crimson Red (`#CE1126`), Onyx Black (`#111315`), and Crisp White (`#FFFFFF`) — appear through a slim diagonal top flag accent, the T&T emblem, primary action buttons, and high-priority signals, capped at **<= 10% visual area** so red never causes alert fatigue.
- **Zero cramped mobile tables:** On Compact viewports (`<640px`), wide data tables either adapt cleanly to stacked cards or provide explicit horizontal scroll cues without ever causing page-level horizontal overflow.

---

## 2. Unified Design Tokens

### 2.1 Color Tokens (M3 Tonal Surface Ladder + T&T Flag Palette)

| Token | Light Mode | Dark Mode | Usage & Contrast Rule |
|---|---|---|---|
| `--surface-canvas` | `#F5F6F8` | `#0C0D10` | Page background canvas |
| `--surface-card` | `#FFFFFF` | `#16181D` | Primary content cards & panels |
| `--surface-subtle` | `#F0F2F5` | `#1E2128` | Inset metric wells, table headers, segmented track |
| `--surface-elevated` | `#FFFFFF` | `#1F232B` | Modals, dropdowns, floating sheets |
| `--border-subtle` | `#E4E7EC` | `#262A33` | Internal dividers & card hairlines |
| `--border-default` | `#D0D5DD` | `#343A46` | Form inputs & interactive control borders |
| `--text-primary` | `#111315` | `#F7F8FA` | Primary headings & body copy (WCAG AAA) |
| `--text-secondary` | `#475467` | `#A0A8B8` | Supporting labels, metadata, captions (WCAG AA >= 4.5:1) |
| `--text-muted` | `#667085` | `#848D9F` | Placeholders & tertiary timestamps |
| `--brand-red` (`--primary`) | `#CE1126` | `#E0243A` | Primary CTA buttons, active tab indicator, readiness progress |
| `--brand-red-hover` | `#AD0E20` | `#F03A4E` | Hover state for primary buttons |
| `--brand-red-soft` | `rgba(206, 17, 38, 0.10)` | `rgba(224, 36, 58, 0.16)` | Soft T&T accent tint |
| `--brand-ink` | `#111315` | `#F7F8FA` | High-contrast secondary actions & active filter pills |
| `--brand-ink-fg` | `#FFFFFF` | `#111315` | Foreground text on `--brand-ink` |
| `--status-success` | `#157347` | `#3DD68C` | Verified IDs, AES-256 locked, digital scans ready |
| `--status-warning` | `#B45309` | `#F5B73B` | Missing PINs, CRA review flags, Tobago/FIA reviews |
| `--status-error` | `#B42318` | `#F97066` | Missing original deeds, FIA licence blocks, critical alerts |

### 2.2 Typography Tokens (Apple HIG + Carbon Tabular Numerals)

| Token | Font / Value | Size / Line-Height | Weight & Tracking | Usage |
|---|---|---|---|---|
| `--font-sans` | `-apple-system, BlinkMacSystemFont, "SF Pro Text", "Segoe UI", system-ui, sans-serif` | Base `14px / 1.5` | `400` | Default UI text |
| `--font-mono` | `ui-monospace, "SF Mono", "Cascadia Code", Menlo, monospace` | `12px–13px / 1.4` | `500` | PINs, Deed/Folio #, TTD/CAD figures |
| `Type · Page Title` | `--font-sans` | `20px–22px / 1.25` | `600`, `-0.02em` | App brand header (`<h1>`) |
| `Type · Section Title` | `--font-sans` | `16px / 1.35` | `600`, `-0.015em` | Card & module headings (`<h2>`) |
| `Type · Card Title` | `--font-sans` | `14px / 1.4` | `600`, `-0.01em` | Property, Heir, Vault card titles (`<h3>`) |
| `Type · Body` | `--font-sans` | `14px / 1.5` | `400` | Descriptions, notes, checklist copy |
| `Type · Label / Meta` | `--font-sans` | `12px / 1.4` | `500` | Minimum allowed font size (`>= 12px` everywhere) |
| `Tabular Figures` | `font-variant-numeric: tabular-nums` | — | — | Required on all TTD, CAD, percentages, counts, dates |

### 2.3 Spacing Scale (Microsoft Fluent 2 — Strict `4px` Grid)

| Token | Value | Standard Usage |
|---|---|---|
| `--space-1` | `4px` | Inline icon-to-label gap, micro badge padding |
| `--space-2` | `8px` | Tight control groups, form label-to-input gap |
| `--space-3` | `12px` | Compact card internal gap, grid gutter on mobile |
| `--space-4` | `16px` | Standard card padding (mobile), section gutter |
| `--space-5` | `20px` | Standard card padding (desktop), modal section spacing |
| `--space-6` | `24px` | Primary vertical rhythm between page sections |
| `--space-8` | `32px` | Desktop outer page horizontal padding |

### 2.4 Border Radii & Elevation Shadows (HIG + Fluent 2)

| Token | Value | Usage |
|---|---|---|
| `--radius-sm` | `6px` | Status badges, inline tags, small chips |
| `--radius-md` | `8px` | Inputs, buttons, segmented controls, inner KPI tiles |
| `--radius-lg` | `12px` | Primary cards, section panels, modal containers |
| `--radius-full` | `9999px` | Progress bars, pills |
| `--shadow-card` | `0 1px 2px rgba(16,24,40,0.05), 0 1px 3px rgba(16,24,40,0.04)` | Resting card elevation (light mode) |
| `--shadow-modal` | `0 16px 40px rgba(16,24,40,0.18), 0 4px 12px rgba(16,24,40,0.08)` | Modals & floating overlays |
| `--focus-ring` | `0 0 0 2px var(--surface-card), 0 0 0 4px var(--brand-red)` | Keyboard focus-visible indicator |

### 2.5 Component Sizing & Interactive States

| Component | Desktop Height | Mobile Height (HIG Touch Min) | States Required |
|---|---|---|---|
| Primary / Secondary Button | `36px` (`py-2 px-3.5`) | `>= 44px` (`min-h-[44px] sm:min-h-[36px]`) | Rest, Hover, Active (`scale(0.99)`), Focus-Visible, Disabled |
| Text Input / Select | `40px` | `44px` | Rest, Hover border, Focus ring, Invalid |
| Primary Nav Tab | `38px` | `44px` | Inactive, Hover, Selected (`aria-selected="true"`) |
| Checkbox / Inline Toggle | `20px` inside `>= 44px` hit row | `>= 44px` tap row | Checked, Unchecked, Focus-Visible |

### 2.6 Responsive Breakpoints & Grid System (Material Design 3 Window Classes)

| Class | Viewport Width | Container | Columns | Layout Adaptation |
|---|---|---|---|---|
| **Compact (Mobile)** | `< 640px` (verified at `390×844`) | `100%`, `px-4` (`16px`) | `1 col` (KPIs `2 col`) | Full-width mode switcher, horizontally scrollable tab bar with active snap, stacked header actions, card-first data rows (zero horizontal page overflow), `>= 44px` tap targets |
| **Medium (Tablet)** | `640px – 1023px` (verified at `768×1024`) | `100%`, `px-6` (`24px`) | `2 col` cards, `2 col` KPIs | Balanced two-column property/alert/vault cards, single-row header utility controls |
| **Expanded (Desktop)** | `>= 1024px` (verified at `1440×900`) | `max-w-[1280px]`, `px-8` (`32px`) | `3 col` overview, `4 col` KPIs, `2 col` detail cards | Full horizontal header bar, side-by-side readiness ring + KPI grid + contacts card, wide tabular displays |

---

## 3. Progressive Disclosure: Focus View & Conversational Interview

To prevent first-run cognitive overload (Apple HIG *Progressive Disclosure*):
- **Calm Default Landing (`Focus View`):** The default `Readiness` view shows a concise **Estate Snapshot**, a **Guided Interview** entry card, and **Your Next 3 Recommended Steps**, paired with a prominent `Focus View ↔ Full Dashboard` segmented toggle for instant access to the 5 Readiness Pillars and full IBM Carbon Watchlist.
- **Conversational Q&A Interview (`max-w-[680px]` centered thread):** Gathers estate data across 6 short stages (~5 min) with answered history cards, **"Not sure yet — add to follow-up list"** quick replies, and an inline **"+ Add more details (optional)"** disclosure on every stage.
- **"Sit-Down Guide with Father" Toggle:** Adapts every conversational prompt into respectful, living-family phrasing suitable for filling out together with her father on a visit or call, hiding urgent post-passing/probate jargon while active.

---

## 4. Mandatory Verification Checklist (Before Shipping Any UI Change)

Every frontend modification must pass automated and visual inspection on **Desktop (`1440×900`)**, **Tablet (`768×1024`)**, and **Mobile (`390×844`)**:
1. **Zero horizontal page overflow** (`scrollWidth <= innerWidth`) across every tab and interview stage.
2. **Minimum text size >= `12px`** everywhere (including badges, table cells, SVG labels).
3. **Mobile touch ergonomics:** Primary buttons, tabs, quick-reply chips, and inputs meet `>= 44px` height on Compact (`<640px`).
4. **Clear visual hierarchy:** Only one dominant primary CTA per section; crisp contrast in both light and dark modes; balanced whitespace on the `4px` grid.
5. **Zero console errors** and verified Web Crypto persistence round-trip.
