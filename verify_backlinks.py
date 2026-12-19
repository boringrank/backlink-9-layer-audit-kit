#!/usr/bin/env python3
"""Zero-dependency logged-out HTML backlink & noindex verifier CLI (MIT, BoringRank)."""
import argparse, json, re, urllib.request
from html.parser import HTMLParser

class LinkAuditParser(HTMLParser):
    def __init__(self, target_domain: str):
        super().__init__()
        self.target = target_domain.lower().lstrip("www.")
        self.noindex = False
        self.links = []
        self._cur = None

    def handle_starttag(self, tag, attrs):
        a = dict((k.lower(), v or "") for k, v in attrs)
        if tag.lower() == "meta" and "robots" in a.get("name", "").lower():
            if "noindex" in a.get("content", "").lower():
                self.noindex = True
        elif tag.lower() == "a":
            href = a.get("href", "")
            if self.target in href.lower():
                rel = a.get("rel", "").lower()
                is_dofollow = not any(x in rel.split() for x in ("nofollow", "ugc", "sponsored"))
                self._cur = {"href": href, "rel": rel or "(none)", "dofollow": is_dofollow, "anchor": ""}

    def handle_data(self, data):
        if self._cur is not None:
            self._cur["anchor"] += data

    def handle_endtag(self, tag):
        if tag.lower() == "a" and self._cur is not None:
            self._cur["anchor"] = " ".join(self._cur["anchor"].split())
            self.links.append(self._cur)
            self._cur = None

def audit_url(url: str, domain: str, timeout: int = 12) -> dict:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "BoringRank-OpenSource-Verifier/1.0"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            status = resp.status
            x_robots = resp.headers.get("X-Robots-Tag", "")
            html = resp.read().decode("utf-8", "ignore")
            parser = LinkAuditParser(domain)
            parser.feed(html)
            noindex = parser.noindex or ("noindex" in x_robots.lower())
            return {
                "url": url,
                "http_status": status,
                "noindex": noindex,
                "verified_live": status == 200 and not noindex and len(parser.links) > 0,
                "links_found": parser.links,
            }
    except Exception as e:
        return {"url": url, "http_status": None, "noindex": None, "verified_live": False, "error": str(e)}

def main():
    ap = argparse.ArgumentParser(description="Logged-out HTML backlink & noindex verifier by BoringRank")
    ap.add_argument("--domain", required=True, help="Target domain, e.g. boringrank.com")
    ap.add_argument("--url", nargs="+", required=True, help="One or more third-party URLs to audit")
    args = ap.parse_args()
    results = [audit_url(u, args.domain) for u in args.url]
    print(json.dumps(results, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
