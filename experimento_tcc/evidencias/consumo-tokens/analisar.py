#!/usr/bin/env python3
"""Resume runs.json por tarefa x condição e aplica Mann-Whitney exato (bicaudal, n=5 vs 5)."""
import json, statistics as st, pathlib
from scipy.stats import mannwhitneyu
rows = json.load(open(pathlib.Path(__file__).with_name('runs.json')))
for t in ['M1', 'M2', 'M3']:
    g = {s: [q for q in rows if q['tarefa'] == t and q['suite'] == s] for s in ['tradicional', 'intermediaria', 'modular']}
    for s, v in g.items():
        tk = [q['tokens'] for q in v]; tc = [q['tool_uses'] for q in v]
        print(t, s, 'tokens', st.median(tk), min(tk), max(tk), 'chamadas', st.median(tc), min(tc), max(tc))
    for a, b in [('modular', 'tradicional'), ('modular', 'intermediaria'), ('intermediaria', 'tradicional')]:
        ta = [q['tokens'] for q in g[a]]; tb = [q['tokens'] for q in g[b]]
        print('  ', a, 'vs', b, 'razão', round(st.median(ta) / st.median(tb), 2),
              'p', round(mannwhitneyu(ta, tb, alternative='two-sided', method='exact').pvalue, 4))
