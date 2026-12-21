#!/usr/bin/env python3
# Find the public social-media and profile links that an official page gives, and read the public
# profile of an account that such a page links to. Public pages only. Standard library only.
#
#   python3 social_links.py page --url https://example.org/lab/ --out work/jane-roe/social_links.md
#   python3 social_links.py page --file work/jane-roe/lab.html --out work/jane-roe/social_links.md
#   python3 social_links.py mastodon --acct @name@instance.example --out work/jane-roe/mastodon.md
#   python3 social_links.py mastodon --acct @name@instance.example --official-url https://example.org/ --out work/jane-roe/mastodon.md
#   python3 social_links.py bluesky --handle name.bsky.social --out work/jane-roe/bluesky.md
#   python3 social_links.py github --user login --out work/jane-roe/github.md
#   python3 social_links.py github --user login --official-url https://example.org/ --out work/jane-roe/github.md
#
# Rules built in:
#   - Only links that an official page (the lab page, the institution page) actually gives are
#     listed. A guessed account with the same name is never listed as the person.
#   - A URL is fetched only if robots.txt allows it. No login, no cookies, no private or locked
#     accounts, no pages behind a sign-in or a security check.
#   - The Mastodon, Bluesky and GitHub lookups use the public profile endpoints only. They record
#     the public profile fields. They do not read the posts, the followers or any private data.
#     GitHub is read from the public users API with no token.
#   - Optional --official-url on mastodon and github is a local text check of whether the profile
#     fields or the GitHub blog field point back to that site. It does not fetch a third page.
#   - X, Facebook, Instagram, LinkedIn, Threads, Xiaohongshu and Douyin need a sign-in to view:
#     the script lists the link and stops. Look by eye if you must, and write not checked when
#     you could not.
#   - A link on an official page ties an account to the person or to the institution. Decide
#     which by reading the account. No link found is unknown, not proof that no account exists.

import argparse
import os
import re
import sys
import urllib.parse
from html.parser import HTMLParser

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import die, fetch, fetch_json, now_stamp, run, sha256_bytes, write_new
from lab_page import robots_allows

PLATFORMS = [
    ("X", r"(^|\.)(x|twitter)\.com$"),
    ("Bluesky", r"(^|\.)bsky\.app$"),
    ("Mastodon or similar", r"(mastodon|genomic\.social|fosstodon|hachyderm|scholar\.social|sciences\.social|\.social$)"),
    ("LinkedIn", r"(^|\.)linkedin\.com$"),
    ("Facebook", r"(^|\.)facebook\.com$"),
    ("Instagram", r"(^|\.)instagram\.com$"),
    ("YouTube", r"(^|\.)(youtube\.com|youtu\.be)$"),
    ("GitHub", r"(^|\.)github\.com$"),
    ("Google Scholar", r"(^|\.)scholar\.google\."),
    ("ResearchGate", r"(^|\.)researchgate\.net$"),
    ("ORCID", r"(^|\.)orcid\.org$"),
    ("Weibo", r"(^|\.)weibo\.(com|cn)$"),
    ("Zhihu", r"(^|\.)zhihu\.com$"),
    ("WeChat", r"(^|\.)weixin\.qq\.com$"),
    ("Threads", r"(^|\.)threads\.net$"),
    ("Bilibili", r"(^|\.)bilibili\.com$"),
    ("Xiaohongshu", r"(^|\.)(xiaohongshu\.com|xhslink\.com)$"),
    ("Douyin", r"(^|\.)douyin\.com$"),
    ("Podcast", r"(^|\.)(xiaoyuzhoufm\.com|podcasts\.apple\.com)$"),
]
SIGN_IN_ONLY = {"X", "LinkedIn", "Facebook", "Instagram", "Threads", "Xiaohongshu", "Douyin"}
SHARE_PATH = re.compile(r"/(sharer|share|intent|dialog)\b", re.I)
URL_IN_TEXT = re.compile(r"https?://[^\s\"'<>]+", re.I)
HREF_IN_HTML = re.compile(r"""href=["']([^"']+)["']""", re.I)


class Links(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.items = []
        self.cur = None

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            a = dict(attrs)
            if a.get("href"):
                self.cur = {"href": a["href"], "rel": a.get("rel") or "", "text": ""}

    def handle_data(self, data):
        if self.cur is not None:
            self.cur["text"] += data

    def handle_endtag(self, tag):
        if tag == "a" and self.cur is not None:
            self.items.append(self.cur)
            self.cur = None


def platform_of(url):
    parts = urllib.parse.urlsplit(url)
    host = parts.netloc.lower()
    path = parts.path or ""
    if re.search(r"(^|\.)open\.spotify\.com$", host):
        if "/show/" in path or "/episode/" in path:
            return "Podcast"
        return None
    for name, pat in PLATFORMS:
        if re.search(pat, host):
            return name
    return None


def canonical_site(url):
    # Host without a leading www., and path without a trailing slash. Scheme is ignored.
    text = (url or "").strip()
    if not text:
        return None
    if "://" not in text:
        text = "https://" + text
    parts = urllib.parse.urlsplit(text)
    host = (parts.hostname or "").lower()
    if host.startswith("www."):
        host = host[4:]
    if not host:
        return None
    path = (parts.path or "").rstrip("/")
    return host, path


def url_matches_official(candidate, official_url):
    got = canonical_site(candidate)
    want = canonical_site(official_url)
    if not got or not want:
        return False
    if got[0] != want[0]:
        return False
    if want[1]:
        return got[1] == want[1] or got[1].startswith(want[1] + "/")
    return True


def extract_urls(text):
    found = []
    seen = set()
    raw = text or ""
    for item in HREF_IN_HTML.findall(raw) + URL_IN_TEXT.findall(raw):
        item = item.rstrip(").,;]")
        if item and item not in seen:
            seen.add(item)
            found.append(item)
    return found


def backlink_status(candidate_urls, official_url):
    # Local text check only. Does not fetch the official site or any other page.
    if not official_url:
        return "not checked (no --official-url)"
    for item in candidate_urls or []:
        if url_matches_official(item, official_url):
            return "yes"
        for nested in extract_urls(item):
            if url_matches_official(nested, official_url):
                return "yes"
    return "no"


def mastodon_field_urls(fields):
    urls = []
    for field in fields or []:
        urls.extend(extract_urls(field.get("value") or ""))
        plain = strip_html(field.get("value") or "")
        if plain:
            urls.append(plain)
            urls.extend(extract_urls(plain))
    return urls


def github_blog_urls(blog):
    text = (blog or "").strip()
    if not text:
        return []
    urls = [text]
    urls.extend(extract_urls(text))
    return urls


def format_github(data, raw, source, official_url=None, fetched=None):
    blog = data.get("blog") or ""
    status = backlink_status(github_blog_urls(blog), official_url)
    stamp = fetched if fetched is not None else now_stamp()
    out = ["# GitHub public profile: " + str(data.get("html_url") or ""), "",
           "- Source: " + str(source),
           "- Fetched: " + stamp,
           "- sha256 of reply: " + sha256_bytes(raw),
           "- Login: " + str(data.get("login") or ""),
           "- Name: " + str(data.get("name") or ""),
           "- Bio: " + " ".join(str(data.get("bio") or "").split()),
           "- Company: " + str(data.get("company") or ""),
           "- Location: " + str(data.get("location") or ""),
           "- Blog: " + str(blog),
           "- Public repos: " + str(data.get("public_repos") if data.get("public_repos") is not None else ""),
           "- Account created: " + str(data.get("created_at") or ""),
           "- Account updated: " + str(data.get("updated_at") or ""),
           "- Backlink to official site: " + status,
           "",
           "Not collected: followers, followed accounts, private repositories and the activity feed. "
           "Whether this account is the person must be shown by a link from an official page "
           "(rel=me or a plain link), not by the name.", ""]
    return "\n".join(out)


def cmd_page(args):
    meta = []
    if args.url:
        if not robots_allows(args.url):
            die("robots.txt does not allow this page: " + args.url)
        raw, final = fetch(args.url, headers={"Accept": "text/html"})
        if re.search(rb"(captcha|turnstile|security check|please sign in|log in to continue)", raw[:20000], re.I):
            die("the page looks like a sign-in or security check: do not go around it")
        meta += ["- Source: " + final, "- Fetched: " + now_stamp(), "- sha256 of page: " + sha256_bytes(raw)]
        base = final
    else:
        with open(args.file, "rb") as fh:
            raw = fh.read()
        meta += ["- File: " + os.path.basename(args.file), "- sha256 of file: " + sha256_bytes(raw)]
        base = ""
    p = Links()
    p.feed(raw.decode("utf-8", errors="replace"))
    rows, seen = [], set()
    for it in p.items:
        url = urllib.parse.urljoin(base, it["href"].strip())
        name = platform_of(url)
        if not name or SHARE_PATH.search(url) or url in seen:
            continue
        seen.add(url)
        rel_me = "yes" if "me" in it["rel"].split() else "no"
        text = " ".join(it["text"].split())[:40] or "(no text)"
        rows.append((name, url, text, rel_me))
    out = ["# Social and profile links found on the page", "",
           "A link on an official page ties an account to the person or to the institution. Decide which by "
           "reading the account. Absence of a link is unknown, not proof that no account exists.", ""]
    if rows:
        out += ["| Platform | Address | Link text | rel=me |", "|---|---|---|---|"]
        for name, url, text, rel_me in rows:
            out.append("| %s | %s | %s | %s |" % (name, url, text.replace("|", "/"), rel_me))
        need = sorted({r[0] for r in rows if r[0] in SIGN_IN_ONLY})
        if need:
            out += ["", "Needs a sign-in to view, so not read by this script: " + ", ".join(need) + "."]
    else:
        out.append("No links to social or profile sites were found on this page: unknown.")
    out += [""] + meta
    text = "\n".join(out) + "\n"
    write_new(args.out, text)
    print(text)


def strip_html(s):
    return " ".join(re.sub(r"<[^>]+>", " ", s or "").replace("&amp;", "&").split())


def cmd_mastodon(args):
    m = re.match(r"^@?([\w.-]+)@([\w.-]+)$", args.acct.strip())
    if not m:
        die("use the form @name@instance.example")
    user, host = m.group(1), m.group(2)
    if not robots_allows("https://%s/api/v1/accounts/lookup" % host):
        die("robots.txt does not allow the lookup on " + host)
    data, raw, final = fetch_json("https://%s/api/v1/accounts/lookup" % host, params={"acct": user})
    fields = "; ".join("%s: %s" % (f.get("name"), strip_html(f.get("value"))) for f in data.get("fields", []))
    out = ["# Mastodon public profile: " + str(data.get("url")), "",
           "- Source: " + final,
           "- Fetched: " + now_stamp(),
           "- sha256 of reply: " + sha256_bytes(raw),
           "- Display name: " + str(data.get("display_name")),
           "- Bio: " + strip_html(data.get("note")),
           "- Linked fields: " + (fields or "none"),
           "- Account created: " + str(data.get("created_at")),
           "- Posts: %s; date of last post: %s" % (data.get("statuses_count"), data.get("last_status_at") or "no posts"),
           "- Automated account flag: " + str(data.get("bot")),
           "- Backlink to official site: " + backlink_status(mastodon_field_urls(data.get("fields")),
                                                            getattr(args, "official_url", None)),
           "",
           "Not collected: followers, followed accounts and the posts themselves. Whether this account is the "
           "person must be shown by a link from an official page (rel=me or a plain link), not by the name.", ""]
    text = "\n".join(out)
    write_new(args.out, text)
    print(text)


def cmd_github(args):
    login = (args.user or "").strip().lstrip("@")
    if not login or "/" in login or " " in login:
        die("use a GitHub login")
    url = "https://api.github.com/users/" + urllib.parse.quote(login)
    if not robots_allows(url):
        die("robots.txt does not allow this page: " + url)
    data, raw, final = fetch_json(url)
    text = format_github(data, raw, final, official_url=getattr(args, "official_url", None))
    write_new(args.out, text)
    print(text)


def cmd_bluesky(args):
    handle = args.handle.strip().lstrip("@")
    data, raw, final = fetch_json("https://public.api.bsky.app/xrpc/app.bsky.actor.getProfile", params={"actor": handle})
    out = ["# Bluesky public profile: https://bsky.app/profile/" + handle, "",
           "- Source: " + final,
           "- Fetched: " + now_stamp(),
           "- sha256 of reply: " + sha256_bytes(raw),
           "- Display name: " + str(data.get("displayName")),
           "- Bio: " + " ".join(str(data.get("description") or "").split()),
           "- Account created: " + str(data.get("createdAt") or data.get("indexedAt")),
           "- Posts: " + str(data.get("postsCount")),
           "",
           "Not collected: followers, followed accounts and the posts themselves. The account is the person only "
           "if an official page links to it.", ""]
    text = "\n".join(out)
    write_new(args.out, text)
    print(text)


def main():
    ap = argparse.ArgumentParser(description="Public social links and profiles")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("page")
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--url")
    g.add_argument("--file")
    p.add_argument("--out", required=True)
    p.set_defaults(fn=cmd_page)
    m = sub.add_parser("mastodon")
    m.add_argument("--acct", required=True)
    m.add_argument("--official-url")
    m.add_argument("--out", required=True)
    m.set_defaults(fn=cmd_mastodon)
    b = sub.add_parser("bluesky")
    b.add_argument("--handle", required=True)
    b.add_argument("--out", required=True)
    b.set_defaults(fn=cmd_bluesky)
    gh = sub.add_parser("github")
    gh.add_argument("--user", required=True)
    gh.add_argument("--official-url")
    gh.add_argument("--out", required=True)
    gh.set_defaults(fn=cmd_github)
    args = ap.parse_args()
    args.fn(args)


if __name__ == "__main__":
    run(main)
