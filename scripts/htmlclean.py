"""Sanitize WordPress HTML down to the content-schema tag set. Load with importlib (scripts run with -I)."""
import re, html
from html.parser import HTMLParser
ALLOWED = {'p', 'h2', 'h3', 'ul', 'ol', 'li', 'a', 'strong', 'em', 'blockquote', 'table', 'thead', 'tbody', 'tr', 'th', 'td'}
MAP = {'h1': 'h2', 'h2': 'h2', 'h3': 'h3', 'h4': 'h3', 'h5': 'h3', 'h6': 'h3', 'b': 'strong', 'i': 'em', 'figcaption': 'p', 'tfoot': 'tbody'}
BLOCK = {'p', 'h2', 'h3', 'li', 'td', 'th', 'blockquote'}
DROP = {'script', 'style', 'iframe', 'svg', 'form', 'button', 'noscript', 'select', 'input'}
class _C(HTMLParser):
    def __init__(self, links_text=None):
        super().__init__(convert_charrefs=True)
        self.out = []; self.stack = []; self.skip = 0; self.implicit = False
    def _open_p(self):
        if not self.stack or self.stack[-1] in ('ul', 'ol', 'table', 'thead', 'tbody', 'tr'):
            if self.stack and self.stack[-1] in ('ul', 'ol', 'table', 'thead', 'tbody', 'tr'): return False
            self.out.append('<p>'); self.implicit = True; return True
        return True
    def handle_starttag(self, tag, attrs):
        if tag in DROP:
            if tag != 'input': self.skip += 1
            return
        if self.skip: return
        if tag == 'br':
            if self.stack and self.stack[-1] == 'p' or self.implicit:
                self.out.append('</p><p>')
            return
        t = MAP.get(tag, tag)
        if t not in ALLOWED: return
        if t == 'a':
            href = dict(attrs).get('href', '') or ''
            if not re.match(r'(https?://|mailto:|/|#)', href): return self.stack.append('~a')
            if self.implicit is False and (not self.stack): self.out.append('<p>'); self.implicit = True
            self.out.append(f'<a href="{html.escape(href, quote=True)}">'); return self.stack.append('a')
        if t in ('strong', 'em'):
            if not self.stack and not self.implicit: self.out.append('<p>'); self.implicit = True
            self.out.append(f'<{t}>'); return self.stack.append(t)
        if self.implicit and t in BLOCK | {'ul', 'ol', 'table'}:
            self.out.append('</p>'); self.implicit = False
        self.out.append(f'<{t}>'); self.stack.append(t)
    def handle_endtag(self, tag):
        if tag in DROP: self.skip = max(0, self.skip - 1); return
        if self.skip: return
        t = MAP.get(tag, tag)
        if t == 'a':
            if '~a' in self.stack and self.stack[-1] == '~a': self.stack.pop(); return
        if t not in ALLOWED: return
        if t in self.stack:
            while self.stack:
                x = self.stack.pop()
                if x != '~a': self.out.append(f'</{x}>')
                if x == t: break
    def handle_data(self, d):
        if self.skip: return
        if not d.strip() and not self.stack: return
        if not self.stack and not self.implicit: self.out.append('<p>'); self.implicit = True
        if self.stack and self.stack[-1] in ('ul', 'ol', 'table', 'thead', 'tbody', 'tr') and not d.strip(): return
        self.out.append(html.escape(d, quote=False))
def clean_html(src):
    c = _C(); c.feed(src or '')
    while c.stack:
        x = c.stack.pop()
        if x != '~a': c.out.append(f'</{x}>')
    if c.implicit: c.out.append('</p>')
    s = ''.join(c.out)
    s = s.replace('\xa0', ' ')
    for _ in range(3):
        s = re.sub(r'<p>\s*</p>', '', s); s = re.sub(r'<(strong|em)>\s*</\1>', '', s)
        s = re.sub(r'<p>(\s*<(?:strong|em)>\s*(?:&nbsp;)?\s*</(?:strong|em)>\s*)*</p>', '', s)
    s = re.sub(r'</p><p>', '</p>\n<p>', s)
    return re.sub(r'[ \t]+', ' ', s).strip()
def text_of(src):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', src or ''))).strip()
