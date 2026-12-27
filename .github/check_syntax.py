"""Syntax check of every Python file, JavaScript file and <script> block of the pages. Runs nothing from them.

Usage:  python .github/check_syntax.py      (needs Node.js; exit code 1 if there is an error)
"""
import ast
import json
import os
import re
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = re.compile(r'<script\b([^>]*)>(.*?)</script>', re.S | re.I)


def read(path):
    with open(path, encoding='utf-8-sig') as f:
        return f.read()


def node_error(src, module, tmp):
    """Error text of node --check, or None if the source is fine."""
    path = os.path.join(tmp, 'block.mjs' if module else 'block.cjs')
    with open(path, 'w', encoding='utf-8') as f:
        f.write(src)
    r = subprocess.run(['node', '--check', path], capture_output=True, text=True, encoding='utf-8')
    return None if r.returncode == 0 else r.stderr.strip()


def page_scripts(html):
    """(source, is module) of each inline script, with blank lines in front so that errors keep the line of the page."""
    for m in SCRIPT.finditer(html):
        attrs, src = m.groups()
        if re.search(r'\bsrc\s*=', attrs):
            continue
        kind = re.search(r'\btype\s*=\s*["\']?([^"\'\s>]+)', attrs)
        kind = kind.group(1).lower() if kind else 'text/javascript'
        if kind in ('text/javascript', 'module'):
            yield '\n' * html.count('\n', 0, m.start(2)) + src, kind == 'module'


def main():
    files = subprocess.run(['git', 'ls-files', '-z', '--cached', '--others', '--exclude-standard'], cwd=ROOT,
                           capture_output=True, check=True).stdout.decode('utf-8').split('\0')
    errors, count = [], {'.py': 0, '.js': 0, '.html': 0, '.json': 0}
    with tempfile.TemporaryDirectory() as tmp:
        for name in files:
            ext, path = os.path.splitext(name)[1], os.path.join(ROOT, name)
            if ext not in count or not os.path.exists(path):
                continue
            count[ext] += 1
            try:
                if ext == '.py':
                    ast.parse(read(path), name)
                elif ext == '.json':
                    json.loads(read(path))
                else:
                    blocks = [(read(path), False)] if ext == '.js' else page_scripts(read(path))
                    errors += ['%s: %s' % (name, e) for e in (node_error(src, module, tmp) for src, module in blocks) if e]
            except (SyntaxError, ValueError) as e:
                errors.append('%s: %s' % (name, e))
    for e in errors:
        print(e, file=sys.stderr)
    print('%s: %d errors' % (', '.join('%d %s' % (n, ext) for ext, n in count.items()), len(errors)))
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main())
