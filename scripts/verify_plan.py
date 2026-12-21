#!/usr/bin/env python3
"""Check a Markdown plan's structure; does not verify evidence or artifacts."""

import argparse
import re
from pathlib import Path

MAX_BYTES = 262_144
CHECKBOX = re.compile(r"^\s*[-*+]\s+\[([ xX])\]\s*(.*)$")
EVIDENCE = re.compile(r"\|\s*(?:evidence|proof|verified|validated|evidência|prova|verificado|validado)\s*:\s*(\S.*)$", re.IGNORECASE)
STATUS = re.compile(r"^\s*(?:[-*]\s+)?Status:\s*(\S+)\s*$", re.IGNORECASE)
SECTION = re.compile(r"^\s*#{1,6}\s+(.+?)\s*$")
PLACEHOLDER = re.compile(r"^(?:TODO|TBD|N/?A|TO BE DEFINED|PENDING|A DEFINIR|PENDENTE|\.\.\.|<[^>]+>|\[[^]]+\])\s*[.!:]?$", re.IGNORECASE)


def substantive(value):
    value = value.strip().strip('`* ')
    return bool(value and not PLACEHOLDER.fullmatch(value))


def check(text):
    errors = []
    statuses = []
    deliverables = []
    tasks = 0
    section = ''
    fence = None
    for number, line in enumerate(text.splitlines(), 1):
        stripped = line.strip()
        if stripped.startswith(('```', '~~~')):
            token = stripped[:3]
            if fence is None:
                fence = token
            elif fence == token and not stripped.strip(token[0]):
                fence = None
            continue
        if fence is not None:
            continue
        if match := SECTION.match(line):
            section = match.group(1).strip('# ').casefold()
            continue
        if match := STATUS.fullmatch(line):
            statuses.append(match.group(1).upper())
            continue
        if section in ('steps', 'etapas') and (match := CHECKBOX.fullmatch(line)):
            tasks += 1
            if match.group(1) == ' ':
                errors.append(f'line {number}: step is still open')
            else:
                evidence = EVIDENCE.search(match.group(2))
                if not evidence or not substantive(evidence.group(1)):
                    errors.append(f'line {number}: explicit evidence is missing')
        if section in ('deliverables', 'entregáveis') and stripped.startswith(('- ', '* ', '+ ')):
            if substantive(stripped[2:]):
                deliverables.append(stripped[2:])
    if fence is not None:
        errors.append('unclosed code block')
    if statuses != ['DONE']:
        errors.append('exactly one Status: DONE is required')
    if not tasks:
        errors.append('at least one step with a checkbox is required')
    if not deliverables:
        errors.append('at least one item under Deliverables is required')
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('plan', type=Path, help='task_plan.md or legacy todo.md file')
    args = parser.parse_args()
    try:
        if not args.plan.is_file():
            raise ValueError('the plan must be a regular file')
        with args.plan.open('rb') as handle:
            data = handle.read(MAX_BYTES + 1)
        if len(data) > MAX_BYTES:
            raise ValueError('plan exceeds 256 KiB')
        errors = check(data.decode('utf-8-sig'))
    except (OSError, ValueError) as exc:
        errors = [f'plan unavailable or invalid: {exc}']
    if errors:
        print('FAIL: ' + '\nFAIL: '.join(errors))
        return 1
    print('PASS: plan structure; evidence and deliverables not audited')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
