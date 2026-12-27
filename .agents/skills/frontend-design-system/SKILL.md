---
name: frontend-design-system
description: Reusable frontend design and visual QA workflow uniting Apple HIG, Google Material Design 3, Microsoft Fluent 2, and IBM Carbon Design System. Use before building or modifying any web UI to establish DESIGN.md design tokens, enforce responsive 4px-grid layouts, render desktop/tablet/mobile screenshots, inspect visual hierarchy and overflow, and auto-fix defects until verified.
---

# Frontend Design System & Closed-Loop Visual QA Skill

Use this skill whenever designing, building, or refactoring any web page, web app, or interactive UI. It works across **Antigravity, Codex, Claude Code, and Muse**.

## Phase 1: Design System Selection & Tokenization

Before writing or editing UI code, check whether `DESIGN.md` exists at the project root.
- **If `DESIGN.md` exists:** Read it in full and strictly follow its tokens, breakpoints, component sizes, and visual rules.
- **If `DESIGN.md` does not exist:** Evaluate the project's product positioning, target users, and tech stack against the 4 official design systems below, select the best-fit primary system (plus targeted supporting rules where appropriate), and create `DESIGN.md`:

| System | Official Reference | Best Fit For | Signature Rules |
|---|---|---|---|
| **Apple HIG** | `developer.apple.com/design/human-interface-guidelines` | Personal, consumer, calm high-trust apps, mobile-first ergonomics | Clarity, deference, generous whitespace, clear typography hierarchy, `44px` minimum mobile touch targets |
| **Google Material Design 3** | `m3.material.io/foundations/layout` | Cross-device responsive web & mobile apps, dynamic color roles | Compact (`<600px`), Medium (`600–839px`), Expanded (`>=840px`) window classes; tonal surface elevation ladder |
| **Microsoft Fluent 2** | `fluent2.microsoft.design/layout` | Productivity & workflow apps, crisp interaction ergonomics | Strict `4px` spacing ramp (`4/8/12/16/20/24/32/48px`), clean elevation shadows, explicit `rest/hover/pressed/focus/disabled` states |
| **IBM Carbon Design System** | `carbondesignsystem.com` | Complex data displays, financial/legal ledgers, information-dense enterprise UIs | Structured data tables, `tabular-nums`, unambiguous severity/status tokens, scannable density |

### Required Sections in `DESIGN.md`
1. **Selected Design System & Rationale** (tied to product positioning, users, and stack).
2. **Unified Design Tokens** (CSS custom properties covering colors for light & dark mode, typography scale with `>= 12px` floor and `tabular-nums`, `4px` spacing ramp, border radii, elevation shadows, component heights, interactive states, and responsive breakpoints).
3. **Layout & Anti-Pattern Guardrails** (zero horizontal page overflow, restrained primary brand accent usage, mobile card/scroll adaptation for wide tables).

---

## Phase 2: Token-Driven Implementation

1. Define all CSS custom properties in one centralized token block matching `DESIGN.md`.
2. Enforce the **`4px` spacing grid** consistently—avoid arbitrary margins or uneven card padding.
3. Enforce **typography & numeric rigor**: single `<h1>` per page, clear heading hierarchy, `font-variant-numeric: tabular-nums` on every financial figure, count, percentage, or date, and minimum `12px` text size everywhere.
4. Enforce **component sizing & accessibility**:
   - Mobile (`<640px`) interactive controls (buttons, tabs, inputs, selects) must have `>= 44px` tap target height.
   - All interactive controls must expose clear `:hover`, `:active`, and `:focus-visible` states.
5. Enforce **responsive adaptation**:
   - Compact (`390px` mobile): single-column main cards, stacked header/filter controls (no overflowing button bars), horizontally scrollable tab strip with crisp active styling, and responsive tables or stacked cards with zero page-level horizontal scroll.
   - Medium (`768px` tablet): balanced 2-column grids without awkward orphan gaps.
   - Expanded (`1440px` desktop): bounded max container width (`1280px`–`1440px`), structured multi-column overview, generous breathing room.

---

## Phase 3: Real Runtime Rendering & Visual Audit

After completing code changes, **actually render the live page** in a headless browser and inspect it across all three viewport classes using the bundled script `scripts/visual_audit.py` (or an equivalent Playwright runner):

```bash
python3 .agents/skills/frontend-design-system/scripts/visual_audit.py \
  --dir . \
  --entry index.html \
  --out ./visual-audit-output
```

### Mandatory Viewports
- **Desktop:** `1440×900`
- **Tablet:** `768×1024`
- **Mobile:** `390×844`

### Automated DOM Checks + Human-Level Visual Screenshot Inspection
1. Run `visual_audit.py` across every primary view/tab at all 3 viewports.
2. **Actually open and visually inspect the rendered PNG screenshots** (never rely on DOM metrics alone!). Check for:
   - Horizontal overflow (`scrollWidth > innerWidth`) or clipped text/buttons.
   - Misaligned headers, uneven card heights, or awkward whitespace gaps.
   - Confused visual hierarchy (competing bright buttons, weak contrast, overcrowded badges).
   - Undersized touch targets (`< 44px`) on mobile or cramped header chrome.
   - JavaScript console errors or broken external assets.

---

## Phase 4: Proactive Auto-Fix & Re-Verification Loop

Whenever any automated check or visual screenshot review identifies a defect:
1. **Fix the root cause** cleanly in the tokens/CSS/layout (avoid fragile pixel hacks).
2. **Re-run `visual_audit.py`** on all affected viewports and tabs.
3. **Re-inspect the updated screenshots** to confirm the fix resolved the issue without introducing regressions.
4. Report the concrete issues found, fixes applied, and verified pass results across Desktop, Tablet, and Mobile.
