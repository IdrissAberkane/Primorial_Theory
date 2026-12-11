#!/usr/bin/env python3
"""Check stand-alone Lean units with an already installed, pinned compiler."""
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent


def compiler():
    pin = (ROOT / 'lean-toolchain').read_text(encoding='utf-8').strip()
    version = pin.split(':v')[-1]
    if os.environ.get('LEAN_BIN'):
        exe = Path(os.environ['LEAN_BIN']).expanduser().resolve()
    elif shutil.which('elan'):
        # Resolve only a previously installed toolchain. Do not trigger an install.
        rows = subprocess.check_output(['elan', 'toolchain', 'list'], cwd=ROOT, text=True)
        if pin not in {line.split()[0] for line in rows.splitlines() if line.strip()}:
            sys.exit(f'{pin} must already be installed, or set LEAN_BIN to an offline compiler.')
        exe = Path(subprocess.check_output(
            ['elan', 'which', 'lean'], cwd=ROOT, text=True).strip())
    elif shutil.which('lean'):
        exe = Path(shutil.which('lean'))
    else:
        sys.exit(f'No local compiler. Set LEAN_BIN to the Lean {version} binary.')
    info = subprocess.check_output([str(exe), '--version'], cwd=ROOT, text=True).strip()
    print(info, flush=True)
    if not re.search(r'\bversion ' + re.escape(version) + r'[, )]', info):
        sys.exit(f'Version mismatch. This project pins {version}.')
    return str(exe)


def check():
    units = sorted((ROOT / 'Checked').rglob('*.lean'))
    if not units:
        sys.exit('No checked units found.')
    exe = compiler()
    for unit in units:
        name = unit.relative_to(ROOT)
        print(f'Checking {name}', flush=True)
        result = subprocess.run([exe, '-DwarningAsError=true', str(name)], cwd=ROOT,
                                text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        print(result.stdout, end='', flush=True)
        if result.returncode or 'sorryAx' in result.stdout:
            sys.exit(f'Failed to check {name}.')
    print(f'PASS | {len(units)} checked file(s). Imported source text excluded.')


if __name__ == '__main__':
    check()
