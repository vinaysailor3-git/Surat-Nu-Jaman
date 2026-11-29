"""Discover menu folders and prepare a dependency-free GitHub Pages artifact."""
import json
import re
import shutil
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]


class MenuParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_title = False
        self.title = []
        self.description = ''
        self.logo_name = ''
        self.words = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'title':
            self.in_title = True
        if tag == 'meta' and attrs.get('name') == 'description':
            self.description = attrs.get('content', '')
        if tag == 'img' and 'restaurant-logo' in attrs.get('class', '').split():
            self.logo_name = re.sub(r'\s+logo$', '', attrs.get('alt', ''), flags=re.I)
        self.words.extend(attrs[key] for key in ('data-en', 'data-gu') if attrs.get(key))

    def handle_endtag(self, tag):
        if tag == 'title':
            self.in_title = False

    def handle_data(self, data):
        if self.in_title:
            self.title.append(data)


def discover(root):
    shops = []
    for folder in sorted((root / 'menu').iterdir()):
        if not folder.is_dir() or folder.is_symlink() or not (folder / 'index.html').is_file():
            continue
        parser = MenuParser()
        parser.feed((folder / 'index.html').read_text(encoding='utf-8-sig'))
        title = re.sub(r'\s*[—–|\-]\s*menu\s*$', '', ''.join(parser.title), flags=re.I).strip()
        name = parser.logo_name or title or folder.name.replace('-', ' ')
        logos = []
        for directory in (folder / 'assets', folder / 'asset', folder):
            if directory.is_dir():
                logos.extend(sorted(path for path in directory.iterdir()
                                    if path.is_file() and path.stem.lower() == 'logo'
                                    and path.suffix.lower() in ('.png', '.jpg', '.jpeg', '.webp', '.svg', '.gif', '.ico')))
        shops.append({
            'name': name,
            'description': parser.description,
            'cuisine': [],
            'keywords': list(dict.fromkeys(parser.words)),
            'image': quote(logos[0].relative_to(root).as_posix()) if logos else '',
            'url': quote((folder / 'index.html').relative_to(root).as_posix()),
        })
    return shops


def build(root=ROOT):
    shops = discover(root)
    data = json.dumps(shops, ensure_ascii=False, indent=2)
    homepage = (root / 'index.html').read_text(encoding='utf-8')
    # Escape '<' so a shop title cannot terminate the embedded JSON script.
    embedded = data.replace('<', '\\u003c')
    homepage, count = re.subn(
        r'(<script id="shop-directory" type="application/json">)[\s\S]*?(</script>)',
        lambda match: match[1] + '\n' + embedded + '\n' + match[2], homepage)
    if count != 1:
        raise ValueError('Expected one embedded shop-directory block')
    output = root / '_site'
    output.mkdir(exist_ok=True)
    # Copy only public content; repository metadata and build scripts stay private.
    shutil.copytree(root / 'menu', output / 'menu', dirs_exist_ok=True)
    if (root / 'asset').is_dir():
        shutil.copytree(root / 'asset', output / 'asset', dirs_exist_ok=True)
    for filename in ('CNAME', 'robots.txt'):
        if (root / filename).is_file():
            shutil.copy2(root / filename, output / filename)
    (output / 'menu' / 'shops.json').write_text(data + '\n', encoding='utf-8')
    (output / 'index.html').write_text(homepage, encoding='utf-8')
    (output / '.nojekyll').touch()
    print(f'Built {len(shops)} shop listings in {output}')
    return shops


if __name__ == '__main__':
    build()
