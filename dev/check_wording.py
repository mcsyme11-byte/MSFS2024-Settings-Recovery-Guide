#!/usr/bin/env python3
# MSFS 2024 Settings Recovery Guide · the wording and privacy check · © 2026 Malcolm Syme · mcsyme11@gmail.com
#
# Checks the repository against CLAUDE.md's writing and privacy rules (adapted from CMGitR modules/checks, Preflight b9fcc8f):
# neutral wording ("the pilot", never a first name on its own), no chat narrating its own work, and no personal
# details (Windows user folders, e-mail addresses other than the developer credit). Run by the commit check, by
# GitHub after every push and by hand:   python3 dev/check_wording.py   (exit 1 lists every problem).
# It also refuses a document without the patch at the top and the credit line at the end (hand-offs need the patch only).
# Left out on purpose: docs/handoffs/ (hand-offs are kept word for word as written) and docs/CLAUDE-PROJECT-SETUP.md
# (the claude.ai project's instructions, word for word). brand/make.py names the developer in its trademark line.
import os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEXT = ('.md', '.txt', '.cs', '.py', '.js', '.html', '.yml', '.sh', '.bat', '.cmd', '.ps1', '.json', '.css', '.xml',
        '.csproj', '.props', '.sln', '.cfg', '.ini', '.cpp', '.h')
SKIP_DIRS = ('docs/handoffs/', 'node_modules/', '.git/')
SKIP_FILES = {'dev/check_wording.py', 'docs/CLAUDE-PROJECT-SETUP.md'}
EMAILS_OK = {'mcsyme11@gmail.com', 'noreply@anthropic.com', '41898282+github-actions[bot]@users.noreply.github.com'}

RULES = [
    # a first name on its own (the credit "Malcolm Syme" is fine everywhere)
    ('first name', re.compile(r'\bMalcolm\b(?!\s+Syme)'), None),
    # a chat narrating its work in a document ("Claude copies", "Claude will")
    ('chat narration', re.compile(r'\bClaude\s+(copies|copied|runs|ran|installs|installed|will|wrote|writes|did|does|checks|checked|built|builds|made|makes|moved|fixed|added|asks|asked|reads|read|says|said|thinks|tried)\b'), {'CLAUDE.md'}),
    # chat voice left in a document
    ('chat voice', re.compile(r"(?i)\b(want me to|I'd|I can|let me know|I hope this helps)\b"), {'CLAUDE.md'}),
    # a real Windows or Mac user folder (generic ones such as %LOCALAPPDATA% or C:\Users\Pilot in tests are fine)
    ('personal path', re.compile(r'(?i)[A-Z]:\\+Users\\+(?!public\b|default\b|pilot\b|<|%|\.\.\.)[A-Za-z0-9._-]+|/Users/(?!pilot\b|<|\$)[A-Za-z0-9._-]+'), None),
]
EMAIL = re.compile(r'[A-Za-z0-9._%+\-\[\]]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}')


def files():
    if '--files' in sys.argv:
        out = sys.argv[sys.argv.index('--files') + 1:]
    else:
        out = subprocess.run(['git', 'ls-files'], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split('\n')
    for f in out:
        if f and f.endswith(TEXT) and not f.startswith(SKIP_DIRS) and f not in SKIP_FILES:
            yield f


# documents that must start with the patch and end with the credit line (CLAUDE.md, "Credit")
BRAND_SKIP = {'docs/record/front.md', 'docs/record/glossary.md'}


def branding(f, text):
    if not f.endswith('.md') or f in BRAND_SKIP:
        return []
    out = []
    if 'settings-guide-patch-' not in text.split('\n', 1)[0]:
        out.append('%s:1  document without the patch at the top (copy the first line of any other document)' % f)
    if not f.startswith('docs/handoffs/') and 'MSFS 2024 Settings Recovery Guide · © 2026 Malcolm Syme' not in '\n'.join(text.rstrip().split('\n')[-2:]):
        out.append('%s  document without the credit line at the end (copy the last line of any other document)' % f)
    return out


def main():
    problems = []
    for f in files():
        try:
            text = open(os.path.join(ROOT, f), encoding='utf-8', errors='replace').read()
        except (OSError, IsADirectoryError):
            continue
        problems += branding(f, text)
        lines = text.split('\n')
        for n, line in enumerate(lines, 1):
            for name, rx, allowed in RULES:
                if allowed and f in allowed:
                    continue
                if rx.search(line):
                    problems.append('%s:%d  %s  "%s"' % (f, n, name, line.strip()[:140]))
            for m in EMAIL.findall(line):
                if m.lower() not in EMAILS_OK and not m.lower().endswith('@example.com'):
                    problems.append('%s:%d  e-mail address  "%s"' % (f, n, m))
    if problems:
        print('Wording check: %d problem%s (CLAUDE.md, "Writing style" and "Privacy"):' % (len(problems), '' if len(problems) == 1 else 's'))
        print('\n'.join(problems))
        return 1
    print('Wording check: no problems.')
    return 0


sys.exit(main())
