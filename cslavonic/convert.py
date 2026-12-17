# coding: utf-8
from __future__ import print_function, unicode_literals

import re
import os
import unicodedata
import collections
from cslavonic.numerals import CU_TITLO, CU_THOUSAND, CU_NUMBER, cu_parse_int


CU_DIGIT_LETTER = '[' + re.escape(''.join(sorted(CU_NUMBER.keys()))) + ']'
CU_DIGIT_LETTER_NOT = '[^' + re.escape(''.join(sorted(CU_NUMBER.keys()))) + ']'
MAYBE_DIGIT_RE = '(\\b|' + CU_THOUSAND + '{0,2})' + CU_DIGIT_LETTER + '+' + CU_TITLO \
    + CU_DIGIT_LETTER + r'*(?=' + CU_DIGIT_LETTER_NOT + '|$)'
MAYBE_DIGIT_REGEX = re.compile(MAYBE_DIGIT_RE, re.IGNORECASE+re.UNICODE+re.MULTILINE)

POKRYTIE = '\u0487'  # often left out after a superscript letter: гдⷭь for гдⷭ҇ь
TITLO_MARK = re.compile('[\u0483\u2de0-\u2dff\ua674-\ua67b\ua69e\ua69f]')  # titlo, superscript letters
STRESS = re.compile('[\u0300\u0301\u0311]')  # one per word: its own (крⷭ҇ти́тель), else the last rule's (прпⷣбномч҃никъ)

def _replace_digits(text):
    def sub(mtc):
        try:
            return str(cu_parse_int(mtc.group().lower()))
        except ValueError:
            return mtc.group()  # no changes

    return re.sub(MAYBE_DIGIT_REGEX, sub, text)

def expand_titlo(text):
    '''Expands titlo abbreviations and numbers. Rules match in NFD, whatever the input; the result is NFC.'''
    text = _replace_titlo(unicodedata.normalize('NFD', text))
    text = _replace_digits(text)
    return unicodedata.normalize('NFC', text)

def _build_replacer(mapping):

    regexp = re.compile('|'.join('(' + x.replace('.', r'\b').replace(POKRYTIE, POKRYTIE + '?') + ')' for x in mapping.keys()), flags=re.MULTILINE+re.UNICODE+re.IGNORECASE)
    values = list(mapping.values())

    def value(mtc):  # by the rule that matched (гдⷭ҇ь. and гдⷭ҇ь differ), in the case of the source: бг҃а, Бг҃а, БГ҃А
        x, letters = values[mtc.lastindex - 1], [c for c in mtc.group() if c.isalpha()]
        if len(letters) > 1 and all(c.isupper() for c in letters):
            return x.upper()
        return (x[0].upper() if letters[0].isupper() else x[0].lower()) + x[1:]

    def replacer(text):
        def word(w):
            w = w.group()
            if not TITLO_MARK.search(w):  # every rule has one; most words do not
                return w
            matches = list(regexp.finditer(w))
            expanded = [value(m) for m in matches]
            outside = ''.join(w[a:b] for a, b in zip([0] + [m.end() for m in matches], [m.start() for m in matches] + [len(w)]))
            keep = -1 if STRESS.search(outside) else max((i for i, x in enumerate(expanded) if STRESS.search(x)), default=-1)
            out, end = [], 0
            for i, (m, x) in enumerate(zip(matches, expanded)):
                out += [w[end:m.start()], x if i == keep else STRESS.sub('', x)]
                end = m.end()
            return ''.join(out) + w[end:]
        return re.sub(r'\S+', word, text)

    return replacer

def _res(*av):
    return os.path.join(os.path.dirname(__file__), 'resources', *av)

def _read_untitlo_map():
    with open(_res('untitlo.tsv'), 'rb') as f:
        for line in f:
            line = line.decode('utf-8')
            line = line.strip()
            if not line or line[0] == '#':
                continue
            parts = line.split('\t')
            assert len(parts) == 2, parts
            key = unicodedata.normalize('NFD', parts[0]).replace('.', r'\b')
            yield key, parts[1]

_replace_titlo = _build_replacer(collections.OrderedDict(_read_untitlo_map()))
