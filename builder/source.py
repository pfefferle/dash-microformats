"""The profiles of the classic microformats and XFN."""

import re
from html import escape
from urllib.parse import urljoin
from .common import Page, cached, fetch, parse, read, save, text

DOCSET = 'Microformats'
PROFILES = 'https://microformats.org/wiki/profile-uris'
COMBINED = 'https://microformats.org/profile/specs/'
XFN = 'https://gmpg.org/xfn/11'


def download():
    # the wiki page lists all profiles
    content = fetch(PROFILES)
    links = {urljoin(PROFILES, a['href']) for a in parse(content).find_all('a', href=True)}
    names = sorted({match[1] for match in (re.match(r'https?://microformats\.org/profile/([\w-]+)$', link) for link in links) if match})
    if not names:
        raise SystemExit('no profiles found on %s' % PROFILES)
    for name in names:
        save(fetch('https://microformats.org/profile/' + name), 'profile', name + '.html')
    save(fetch(COMBINED), 'specs.html')
    save(fetch(XFN), 'xfn.html')
    save('\n'.join(names).encode(), 'profiles.txt')


def load_profile(file, path, url, name=None):
    with open(cached(*file), 'rb') as fp:
        html = fp.read()  # the encoding is part of the document
    page = Page(path, name, url, html)
    if not name:
        # "hCard 1.0.1 XMDP profile"
        page.name = text(page.soup.title).split()[0]
    page.entries.append((page.name, 'Guide' if name else 'Object', path))
    terms = [tag for tag in page.soup.find_all('dt') if text(tag)]
    if not terms:
        raise SystemExit('%s: no properties found' % url)
    # the combined profile has the same properties again
    page.terms = [(text(tag), 'Property', tag, not name) for tag in terms]
    return page


def load():
    pages = [load_profile(('profile', name + '.html'), 'profile/%s.html' % name, 'https://microformats.org/profile/' + name)
             for name in read('profiles.txt').split()]
    pages.append(load_profile(('xfn.html',), 'xfn.html', XFN))
    html = '<h1>Microformats</h1><ul>%s</ul>' % ''.join(
        '<li><a href="%s">%s</a></li>' % (page.path, escape(page.name)) for page in pages)
    combined = load_profile(('specs.html',), 'specs.html', COMBINED, 'Combined profile')
    html += '<p>The <a href="specs.html">combined profile</a> has the properties of several microformats in one document.</p>'
    html += '<p>See also the <a href="%s">list of the profiles</a> in the wiki.</p>' % PROFILES
    return pages + [combined, Page('index.html', 'Microformats', None, html)]
