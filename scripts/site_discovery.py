#!/usr/bin/env python3
"""Enhance the generated Pages tree; leave RFC submission artifacts untouched."""
import argparse
import html
import json
from pathlib import Path
import re
from xml.etree import ElementTree as ET

BASE = 'https://or13.github.io/draft-steele-vibeslop/'
DRAFT = 'draft-steele-vibeslop.html'
DESCRIPTION = ('AI agents in software delivery: persistent agents, harnesses, software '
               'factories, technical debt, and security. An Internet-Draft by Orie Steele and Michael Lavelle.')
START = '<!-- site-discovery:start -->'
END = '<!-- site-discovery:end -->'
INTRO = '''<section aria-labelledby="about-draft">
<h1 id="about-draft">Vibeslop Confessions: AI agents in software delivery</h1>
<p>An Internet-Draft by Orie Steele and Michael Lavelle describing agent workflows,
software delivery practices, and operational risks. This is a work in progress,
not an IETF standard.</p>
<p><a href="draft-steele-vibeslop.html">Read the latest editor's draft</a> or
<a href="draft-steele-vibeslop.txt">download the plain-text version</a>.
<a href="https://datatracker.ietf.org/doc/draft-steele-vibeslop/">Find submitted versions and document status on the IETF Datatracker</a>.</p>
<h2>What is vibeslop?</h2>
<p>Vibeslop is output generated quickly by an agent from loosely specified intent.
It can be a useful preliminary artifact for feedback or inadequate work presented as finished.</p>
<h2>How do persistent agents differ from task sessions?</h2>
<p>Persistent agents retain ongoing delegated responsibility between tasks.
Ephemeral sessions perform bounded tasks and stop. Both use harnesses; persistence
and human supervision are separate properties.</p>
<nav aria-label="Draft topics"><ul>
<li><a href="draft-steele-vibeslop.html#terminology">Agent terminology and harnesses</a></li>
<li><a href="draft-steele-vibeslop.html#agent-lifetimes">Agent lifetimes and delegation</a></li>
<li><a href="draft-steele-vibeslop.html#software-factory">The software factory pattern</a></li>
<li><a href="draft-steele-vibeslop.html#quality">Technical debt and quality guardrails</a></li>
<li><a href="draft-steele-vibeslop.html#security-considerations">Security considerations</a></li>
</ul></nav></section>'''


def block(text):
    return START + '\n' + text + '\n' + END


def enhance(root):
    for path in root.rglob('*.html'):
        relative = path.relative_to(root)
        public = str(relative) in ('index.html', DRAFT)
        landing = str(relative) == 'index.html'
        source = path.read_text()
        source = re.sub(re.escape(START) + '.*?' + re.escape(END), '', source, flags=re.S)
        # Replace existing metadata instead of creating contradictory duplicates.
        source = re.sub(r'<meta\b[^>]*\bname=["\'](?:description|robots)["\'][^>]*>', '', source, flags=re.I)
        source = re.sub(r'<link\b[^>]*\brel=["\']canonical["\'][^>]*>', '', source, flags=re.I)
        if landing:
            source = re.sub(r'<html(?:\s[^>]*)?>', '<html lang="en">', source, count=1)
            source = re.sub(r'<title>.*?</title>', '<title>Vibeslop Confessions — AI agents in software delivery</title>', source, count=1, flags=re.S)
            # The generated index already has a heading; keep one primary heading.
            source = source.replace('<h1>', '<h2>').replace('</h1>', '</h2>')
            source = source.replace('<body>', '<body>\n' + block(INTRO), 1)
        metadata = '<meta name="robots" content="' + ('index,follow' if public else 'noindex,follow') + '">'
        if public:
            url = BASE if landing else BASE + DRAFT
            title = 'Vibeslop Confessions: AI agents in software delivery' if landing else 'Vibeslop Confessions'
            data = {
                '@context': 'https://schema.org',
                '@type': 'WebPage' if landing else 'TechArticle',
                'name': title, 'description': DESCRIPTION, 'url': url,
                'inLanguage': 'en',
                'author': [{'@type': 'Person', 'name': name} for name in ('Orie Steele', 'Michael Lavelle')],
            }
            if landing:
                data['mainEntity'] = {'@type': 'TechArticle', '@id': BASE + DRAFT}
            metadata += f'\n<link rel="canonical" href="{url}">\n<meta name="description" content="{html.escape(DESCRIPTION, quote=True)}">'
            for key, value in {'og:title': title, 'og:description': DESCRIPTION, 'og:url': url, 'og:type': 'website' if landing else 'article'}.items():
                metadata += f'\n<meta property="{key}" content="{html.escape(value, quote=True)}">'
            metadata += '\n<meta name="twitter:card" content="summary">'
            metadata += f'\n<link rel="sitemap" type="application/xml" href="{BASE}sitemap.xml">'
            metadata += '\n<script type="application/ld+json">' + json.dumps(data).replace('<', '\\u003c') + '</script>'
        if '</head>' not in source:
            raise ValueError(f'Missing HTML head in {path}')
        source = source.replace('</head>', block(metadata) + '\n</head>', 1)
        path.write_text(source)
    namespace = 'http://www.sitemaps.org/schemas/sitemap/0.9'
    ET.register_namespace('', namespace)
    sitemap = ET.Element(f'{{{namespace}}}urlset')
    for url in (BASE, BASE + DRAFT):
        entry = ET.SubElement(sitemap, f'{{{namespace}}}url')
        ET.SubElement(entry, f'{{{namespace}}}loc').text = url
    ET.ElementTree(sitemap).write(root / 'sitemap.xml', encoding='utf-8', xml_declaration=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path)
    enhance(parser.parse_args().directory)
