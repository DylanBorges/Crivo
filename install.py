#!/usr/bin/env python3
"""Local, interactive, offline installer. Copies only the skill payload."""
import argparse
import os
from pathlib import Path
import shutil
import sys
import tempfile

VERSION = '0.2.1'
SOURCE = Path(__file__).resolve().parent
PAYLOAD = ('SKILL.md', 'LICENSE', 'references', 'scripts')
TARGETS = {1: ('Codex / Antigravity (shared project path)', '.agents/skills', '.agents/skills'),
           2: ('Claude Code', '.claude/skills', '.claude/skills'),
           3: ('Gemini CLI', '.gemini/skills', '.gemini/skills'),
           4: ('Antigravity (global config)', '.agents/skills', '.gemini/config/skills')}
COLOR = sys.stdout.isatty() and not os.environ.get('NO_COLOR') and (os.name != 'nt' or os.environ.get('WT_SESSION'))

def paint(text, code):
    return f'\033[{code}m{text}\033[0m' if COLOR else text

def choose(prompt, valid):
    while True:
        answer = input(prompt).strip()
        if answer in valid:
            return answer
        print('Invalid selection / Selecao invalida.')

def install_one(dest):
    # Reject existing symlinks and do not overwrite any installation.
    if dest.exists() or dest.is_symlink():
        return False
    if SOURCE == dest.resolve() or SOURCE in dest.resolve().parents:
        raise ValueError('Destination must be outside the source folder.')
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='.crivo-', dir=dest.parent) as tmp:
        staged = Path(tmp) / 'payload'
        staged.mkdir()
        for name in PAYLOAD:
            src = SOURCE / name
            if src.is_dir():
                shutil.copytree(src, staged / name, ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
            else:
                shutil.copy2(src, staged / name)
        # mkdir fails if a destination appeared after the initial check.
        dest.mkdir()
        try:
            for child in staged.iterdir():
                shutil.move(str(child), str(dest / child.name))
        except Exception:
            # Keep partial files for inspection; do not delete unrelated data.
            raise RuntimeError(f'Partial installation at {dest}; inspect before retrying.')
    return True

def main():
    parser = argparse.ArgumentParser(description='Crivo interactive offline installer')
    parser.add_argument('--project', type=Path, default=Path.cwd(), help='Project root for project-scope installation')
    args = parser.parse_args()
    root = args.project.expanduser().resolve()
    if not root.is_dir():
        parser.error('Project directory does not exist.')
    print(paint('+--------------------------------------------------+','36'))
    print(paint('|  ' + 'CRIVO'.ljust(48) + '|','1;36'))
    print('|  ' + f'Build. Audit. Secure. / v{VERSION}'.ljust(48) + '|')
    print(paint('+--------------------------------------------------+','36'))
    print('  153 controls  |  17 domains  |  Approval required\n')
    print('Select agents / Selecione os agentes (ex.: 1,2)')
    for i, (name, _, _) in TARGETS.items(): print(f'  [{i}] {name}')
    print('  [5] Custom skills directory / Pasta personalizada\n  [0] Cancel')
    while True:
        parts = input('> ').replace(' ', '').split(',')
        if parts == ['0']: return 0
        if all(p in {'1','2','3','4','5'} for p in parts): break
        print('Choose 1-5 separated by commas, or 0.')
    ids = sorted(set(map(int,parts)))
    destinations = []
    if any(i != 5 for i in ids):
        print('\n  [1] Project only / Somente este projeto\n  [2] Global / Todos os projetos\n  [0] Cancel')
        scope = choose('> ', {'0','1','2'})
        if scope == '0': return 0
        for i in ids:
            if i == 5: continue
            _, local, global_ = TARGETS[i]
            destinations.append((root / local if scope == '1' else Path.home() / global_) / 'crivo')
    if 5 in ids:
        custom = input('Skills directory (not the skill itself): ').strip()
        if not custom: return 0
        destinations.append(Path(custom).expanduser().absolute() / 'crivo')
    destinations = list(dict.fromkeys(destinations))
    print('\n' + paint('Installation plan / Plano de instalacao', '1;36'))
    for dest in destinations:
        status = 'EXISTS - SKIP' if dest.exists() or dest.is_symlink() else 'COPY'
        print(f'  [{status}] {dest}')
    print('No scanners, network, source edits or overwrites. / Sem sobrescrever.')
    if choose('Confirm installation? [y/N]: ', {'y','Y','n','N',''}) not in {'y','Y'}:
        print('Cancelled. No files changed.'); return 0
    failures = 0
    for dest in destinations:
        try:
            done = install_one(dest)
            print(paint('[OK]' if done else '[SKIP]', '32' if done else '33'), dest)
        except (OSError, ValueError, RuntimeError) as e:
            failures += 1; print(paint('[ERROR]', '31'), str(e), file=sys.stderr)
    print('\nRestart your agent and ask: Use Crivo to audit this project.')
    return 1 if failures else 0

if __name__ == '__main__':
    try:
        sys.exit(main())
    except (KeyboardInterrupt, EOFError):
        print('\nCancelled.'); sys.exit(130)
