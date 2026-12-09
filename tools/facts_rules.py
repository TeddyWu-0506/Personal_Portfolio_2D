# -*- coding: utf-8 -*-
"""One definition of how each fact is recognised in markup.

Shared by tokenize.py (rewrites sources) and build.py (detects leaks), so the
two can never disagree. Short numeric facts such as "20" or "92%" need explicit
boundaries: a plain substring test would match inside 2026 or 192%.
"""
FACTS_FILE = 'assets/data/facts.json'

RULES = {
 'review.time':    [r'10min → 3min'],
 'review.prov':    [r'口径：单条小红书图文[^<]*'],
 'review.eff':     [r'审核效率 \+70% · 返稿占比 80%→40%'],
 'review.recall':  [r'(?<![\d.])92%(?![\d])'],
 'match.time':     [r'30min → 5min'],
 'match.prov':     [r'口径：从收到 brief[^<]*'],
 'match.eff':      [r'选号效率 \+83% · 中选率 30%→50%'],
 'match.pool':     [r'(?<![\d.])85%(?![\d])'],
 'index.size':     [r'(?<![\d.,])20(?= ?条脱敏)', r'(?<![\d.,])20(?= 位)', r'(?<![\d.,])20(?= 条)'],
 'scale.creators': [r'(?<![\d.])200\+(?= 达人| 博主| 位|筛选|达人筛选| 达人筛选)'],
 'scale.spend':    [r'100W\+'],
 'problem.volume': [r'(?<![\d.])600 条'],
 # Employment spans and titles. PLAN 872 puts a CV/site mismatch at the top of the
 # "most expensive mistakes" list, and a date is exactly the kind of thing that gets
 # edited in one place and forgotten in the other three. '2024.09 — 至今' going stale
 # the moment a role ends is the failure these rules exist to catch.
 'career.ali.role':  [r'用户增长运营 PMO'],
 'career.ali.range': [r'2026\.10 — 至今'],
 'career.pub.role':  [r'Senior Media Executive / AIPM'],
 'career.pub.range': [r'2024\.09 — 2026\.09\.30'],
 'career.bf.role':   [r'高级客户执行'],
 'career.bf.range':  [r'2023\.04 — 2024\.07'],
 # lookbehind: '客户执行' is a suffix of '高级客户执行', and a bare substring rule would
 # flag the BlueFocus title as a leak of the Moli one every single build.
 'career.ml.role':   [r'(?<!高级)客户执行'],
 'career.ml.range':  [r'2021\.11 — 2023\.03'],
}
