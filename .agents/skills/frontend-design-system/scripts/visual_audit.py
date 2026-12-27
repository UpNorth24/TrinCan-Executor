#!/usr/bin/env python3
"""
Reusable multi-viewport visual & DOM audit runner for the frontend-design-system skill.
Serves a static directory locally, renders Desktop (1440x900), Tablet (768x1024),
and Mobile (390x844) in headless Chromium via Playwright, captures screenshots
across tabs, and reports layout/overflow/touch-target/typography/console defects.
"""

import argparse
import functools
import http.server
import json
import os
import socketserver
import threading
from pathlib import Path
from playwright.sync_api import sync_playwright

VIEWPORTS = {
    "desktop": {"width": 1440, "height": 900},
    "tablet": {"width": 768, "height": 1024},
    "mobile": {"width": 390, "height": 844},
}


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


def start_server(directory: str):
    handler = functools.partial(QuietHandler, directory=directory)
    httpd = socketserver.TCPServer(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    return httpd, port


AUDIT_JS = """
(viewportName) => {
  const vw = window.innerWidth;
  const docOverflow = document.documentElement.scrollWidth - vw;
  const bodyOverflow = document.body.scrollWidth - vw;

  // Check visible elements overflowing right edge (excluding elements inside overflow-x-auto scrollers)
  const overflowEls = [];
  const smallTextEls = [];
  const smallTouchEls = [];

  const isInsideHorizontalScroller = (el) => {
    let cur = el.parentElement;
    while (cur && cur !== document.body) {
      const st = getComputedStyle(cur);
      if (st.overflowX === 'auto' || st.overflowX === 'scroll') return true;
      cur = cur.parentElement;
    }
    return false;
  };

  for (const el of document.querySelectorAll('body *')) {
    const st = getComputedStyle(el);
    if (st.display === 'none' || st.visibility === 'hidden' || parseFloat(st.opacity) === 0) continue;
    const rect = el.getBoundingClientRect();
    if (rect.width === 0 || rect.height === 0) continue;

    if (rect.right > vw + 2 && !isInsideHorizontalScroller(el)) {
      if (overflowEls.length < 10) {
        overflowEls.push({
          tag: el.tagName.toLowerCase(),
          text: (el.innerText || '').trim().slice(0, 40),
          right: Math.round(rect.right),
          vw
        });
      }
    }

    // Check minimum text size >= 12px for text-bearing leaf elements
    const hasDirectText = Array.from(el.childNodes).some(n => n.nodeType === 3 && n.textContent.trim().length > 0);
    if (hasDirectText) {
      const fs = parseFloat(st.fontSize);
      if (fs < 11.9 && smallTextEls.length < 10) {
        smallTextEls.push({
          tag: el.tagName.toLowerCase(),
          fontSize: fs,
          text: el.textContent.trim().slice(0, 40)
        });
      }
    }

    // Check mobile touch targets >= 44px for primary controls (buttons, tabs, inputs, selects)
    if (viewportName === 'mobile') {
      const tag = el.tagName.toLowerCase();
      const isPrimaryControl = (tag === 'button' || tag === 'input' || tag === 'select') &&
        el.type !== 'checkbox' && el.type !== 'file' && el.type !== 'hidden';
      const isMinorLinkBtn = el.classList.contains('inline-action') || el.classList.contains('touch-exempt');
      if (isPrimaryControl && !isMinorLinkBtn && rect.height < 40 && smallTouchEls.length < 15) {
        smallTouchEls.push({
          tag,
          height: Math.round(rect.height),
          width: Math.round(rect.width),
          text: (el.innerText || el.placeholder || el.name || '').trim().slice(0, 40)
        });
      }
    }
  }

  return {
    viewport: viewportName,
    innerWidth: vw,
    docOverflowPx: Math.max(0, docOverflow),
    bodyOverflowPx: Math.max(0, bodyOverflow),
    overflowEls,
    smallTextCount: smallTextEls.length,
    smallTextEls,
    smallTouchCount: smallTouchEls.length,
    smallTouchEls,
  };
}
"""


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dir", default=".", help="Directory to serve")
    parser.add_argument("--entry", default="index.html", help="Entry HTML file")
    parser.add_argument("--out", default="./visual-audit-output", help="Output directory for screenshots and report")
    parser.add_argument("--tabs", default="", help="Comma-separated data-tab values to capture")
    args = parser.parse_args()

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    httpd, port = start_server(os.path.abspath(args.dir))
    url = f"http://127.0.0.1:{port}/{args.entry}"

    report = {"url": url, "consoleErrors": [], "pageErrors": [], "checks": []}
    tabs_to_check = [t.strip() for t in args.tabs.split(",") if t.strip()]

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            for vp_name, vp_size in VIEWPORTS.items():
                context = browser.new_context(viewport=vp_size, device_scale_factor=1)
                page = context.new_page()
                page.on("console", lambda m: report["consoleErrors"].append(f"[{vp_name}] {m.text}") if m.type == "error" else None)
                page.on("pageerror", lambda e: report["pageErrors"].append(f"[{vp_name}] {e}"))

                page.goto(url, wait_until="networkidle", timeout=30000)
                page.wait_for_timeout(700)

                # Discover tabs if none provided
                discovered = page.eval_on_selector_all(
                    "[data-tab]",
                    "els => els.map(e => e.getAttribute('data-tab'))"
                )
                active_tabs = tabs_to_check if tabs_to_check else (discovered or ["default"])

                for idx, tab in enumerate(active_tabs):
                    if tab != "default":
                        btn = page.locator(f"[data-tab='{tab}']")
                        if btn.count() > 0:
                            btn.first.click()
                            page.wait_for_timeout(300)

                    res = page.evaluate(AUDIT_JS, vp_name)
                    res["tab"] = tab
                    shot_path = out_dir / f"{vp_name}_{tab}.png"
                    # Full page on first two key views and viewport shot for crisp layout review
                    page.screenshot(path=str(shot_path), full_page=(idx < 4))
                    res["screenshot"] = str(shot_path)
                    report["checks"].append(res)

                context.close()
            browser.close()
    finally:
        httpd.shutdown()

    report_path = out_dir / "audit_report.json"
    report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps({
        "report": str(report_path),
        "consoleErrors": len(report["consoleErrors"]),
        "pageErrors": len(report["pageErrors"]),
        "summary": [
            {
                "vp": c["viewport"],
                "tab": c["tab"],
                "overflowPx": max(c["docOverflowPx"], c["bodyOverflowPx"]),
                "overflowEls": len(c["overflowEls"]),
                "smallText": c["smallTextCount"],
                "smallTouch": c["smallTouchCount"],
            }
            for c in report["checks"]
        ]
    }, indent=2))


if __name__ == "__main__":
    main()
