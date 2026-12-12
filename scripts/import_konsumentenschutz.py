"""Regenere la section Konsumentenschutz de dropshipping.txt.

Source : tableau "problematische Online-Shops" de la Stiftung fuer Konsumentenschutz (CH)
https://www.konsumentenschutz.ch/online-ratgeber/dropshipping-die-stolpersteine-beim-onlinehandel-mit-billigware-aus-china/

Seuls les sites marques "online" sont repris (un domaine mort peut etre rachete par
quelqu'un d'autre). Les domaines deja presents ailleurs dans la liste et ceux de
EXCLUDE ne sont pas repris.

Usage : python scripts/import_konsumentenschutz.py
"""
import html
import re
import urllib.request
from pathlib import Path

URL = "https://www.konsumentenschutz.ch/online-ratgeber/dropshipping-die-stolpersteine-beim-onlinehandel-mit-billigware-aus-china/"
LIST = Path(__file__).resolve().parent.parent / "dropshipping.txt"
BEGIN = "! >>> KONSUMENTENSCHUTZ BEGIN"
END = "! <<< KONSUMENTENSCHUTZ END"
# Faux positifs connus (vraies marques / fabricants)
EXCLUDE = {"de.doogee.com"}


def fetch_domains():
    req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
    page = urllib.request.urlopen(req, timeout=60).read().decode("utf-8")
    table = page[page.find("<table"):page.find("</table>")]
    out = set()
    for tr in re.findall(r"<tr.*?</tr>", table, re.S):
        cells = [re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", c))).strip()
                 for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", tr, re.S)]
        if len(cells) < 5 or cells[4].lower() != "online":
            continue
        d = re.sub(r"^(https?://)?(www\.)?", "", cells[0].lower()).split("/")[0]
        if re.fullmatch(r"[a-z0-9.-]+\.[a-z]{2,}", d):
            out.add(d)
    return out


def main():
    text = LIST.read_text(encoding="utf-8")
    head, rest = text.split(BEGIN, 1)
    _, tail = rest.split(END, 1)
    elsewhere = set(re.findall(r"^\|\|(.+?)\^$", head + tail, re.M))
    domains = sorted(fetch_domains() - elsewhere - EXCLUDE)
    block = "\n".join(f"||{d}^" for d in domains)
    LIST.write_text(f"{head}{BEGIN}\n{block}\n{END}{tail}", encoding="utf-8", newline="\n")
    print(f"{len(domains)} domaines dans la section Konsumentenschutz")


if __name__ == "__main__":
    main()
