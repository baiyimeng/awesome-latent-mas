"""Validate README paper count, quick index, and links."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import re
import time
from urllib.error import HTTPError, URLError
from urllib.parse import unquote, urlsplit
from urllib.request import (
    HTTPRedirectHandler, ProxyHandler, Request, build_opener,
)

LINK = re.compile(r"\]\((<?[^\s)]+>?)\)")
HEADING = re.compile(r"^ {0,3}(#{1,6})\s+(.+?)\s*#*\s*$")
ANCHOR = re.compile(r"""<a\s+(?:name|id)=["']([^"']+)["']""")
PAPER = re.compile(r"^- \*\*\[.*?\]\(([^)\s]+)\)")
ROW = re.compile(r"^\|\s*\[.*?\]\(([^)\s]+)\)\s*\|")
BADGE = re.compile(r"https://img\.shields\.io/badge/papers-(\d+)-")
INDEX_BEGIN = "<!-- paper-index:start -->"
INDEX_END = "<!-- paper-index:end -->"

# Only vetted public hosts. Redirects are subject to the same check.
HOSTS = {
    "aclanthology.org", "arxiv.org", "awesome.re", "conf.researchr.org",
    "doi.org", "dream.ischool.illinois.edu", "drive.google.com",
    "github.com", "hjeon2k.github.io", "huggingface.co", "icml.cc",
    "img.shields.io", "neurips.cc", "openreview.net", "recursivemas.github.io",
    "resource-aware-workshop.github.io", "www.microsoft.com", "www.usenix.org",
    "xuanwang91.github.io", "yifang99.github.io",
}


def anchors(markdown):
    """For the Markdown ATX headings and explicit anchors used in this repo."""
    names = set(ANCHOR.findall(markdown))
    used = set()
    for line in markdown.splitlines():
        heading = HEADING.match(line)
        if not heading:
            continue
        title = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", heading[2])
        slug = re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")
        name = slug
        suffix = 1
        while name in used:
            name = f"{slug}-{suffix}"
            suffix += 1
        used.add(name)
    return names | used


def check_readme(readme, repo):
    md = readme.read_text(encoding="utf-8")
    errors = []
    section = re.findall(r"^## Papers[ \t]*\n((?:(?!^## ).)*)", md, re.M | re.S)
    papers = [] if len(section) != 1 else [
        match[1] for line in section[0].splitlines() if (match := PAPER.match(line))
    ]
    if not papers:
        errors.append("Expected one nonempty ## Papers section.")
    if len(papers) != len(set(papers)):
        errors.append("Duplicate paper URLs under ## Papers.")
    if BADGE.findall(md) != [str(len(papers))]:
        errors.append(f"Expected one papers-{len(papers)} badge.")
    if md.count(INDEX_BEGIN) != 1 or md.count(INDEX_END) != 1 or (
        md.index(INDEX_BEGIN) > md.index(INDEX_END)
    ):
        errors.append("Expected one pair of ordered paper-index markers.")
    else:
        index = md.split(INDEX_BEGIN, 1)[1].split(INDEX_END, 1)[0]
        rows = [match[1] for line in index.splitlines() if (match := ROW.match(line))]
        if rows != papers:
            errors.append(
                f"Quick index has {len(rows)} linked rows for {len(papers)} papers; "
                "its paper URLs and order must match ## Papers."
            )

    current_anchors = anchors(md)
    remote = set()
    for lineno, line in enumerate(md.splitlines(), 1):
        for match in LINK.finditer(line):
            url = match[1].strip("<>")
            try:
                parts = urlsplit(url)
                if parts.scheme or parts.netloc:
                    if parts.scheme in {"https", "http"}:
                        remote.add(parts._replace(fragment="").geturl())
                    continue
                path = (readme.parent / unquote(parts.path)).resolve() if parts.path else readme
                if not path.is_relative_to(repo) or not path.exists():
                    errors.append(f"line {lineno}: invalid local link {url}")
                    continue
                if parts.fragment and path.suffix.lower() == ".md":
                    targets = current_anchors if path == readme else anchors(
                        path.read_text(encoding="utf-8")
                    )
                    if unquote(parts.fragment) not in targets:
                        errors.append(f"line {lineno}: missing heading or anchor {url}")
            except (OSError, ValueError) as exc:
                errors.append(f"line {lineno}: cannot validate {url}: {exc}")
    return errors, remote, len(papers)


def allowed(url):
    try:
        parts = urlsplit(url)
        return (
            parts.scheme == "https"
            and parts.hostname in HOSTS
            and parts.username is None
            and parts.password is None
            and parts.port in (None, 443)
        )
    except ValueError:
        return False


class ApprovedRedirects(HTTPRedirectHandler):
    max_redirections = 4

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if not allowed(newurl):
            return None
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def probe(url):
    # No credentials, inherited proxies, cookies, or response-body processing.
    opener = build_opener(ProxyHandler({}), ApprovedRedirects())
    headers = {"User-Agent": "awesome-latent-mas-link-check/1.0"}

    def request():
        try:
            with opener.open(Request(url, headers=headers), timeout=5) as response:
                return response.status
        except HTTPError as exc:
            exc.close()
            return exc.code
        except (OSError, URLError, ValueError):
            return None

    status = request()
    if status in {404, 410}:
        time.sleep(1)
        retry = request()
        return url, "broken" if retry in {404, 410} else "inconclusive", retry
    return url, "ok" if status and 200 <= status < 300 else "inconclusive", status


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--external", action="store_true", help="Probe allowlisted HTTPS links")
    args = parser.parse_args()
    repo = Path.cwd().resolve()
    readme = repo / "README.md"
    if readme.is_symlink() or not readme.is_file():
        print("Expected a regular README.md at repository root.")
        return 1
    errors, remote, count = check_readme(readme, repo)
    if args.external:
        urls = sorted(filter(allowed, remote))
        print(f"Checking {len(urls)} allowlisted URLs; skipping {len(remote) - len(urls)}.")
        with ThreadPoolExecutor(max_workers=8) as pool:
            for url, outcome, status in pool.map(probe, urls):
                if outcome == "broken":
                    errors.append(f"repeated HTTP 404/410 (last: {status}): {url}")
                elif outcome == "inconclusive":
                    print(f"Inconclusive ({status or 'network error'}): {url}")
    for error in errors:
        print(f"ERROR: {error}")
    if not errors:
        print(f"README checks passed ({count} papers).")
    return bool(errors)


if __name__ == "__main__":
    raise SystemExit(main())
