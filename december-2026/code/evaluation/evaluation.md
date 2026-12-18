# Evaluation

Cases evaluated: 500. Verdicts: PASS 476, PASS_WITH_GAPS 24.

Each verdict comes from `code/evaluate.py`, which re-reads the output file and checks it against the raw tables (not through the allocator). FAIL means a check on evidence, reasoning or the decision failed. PASS_WITH_GAPS means all checks passed but the request seems to ask for something the output does not contain. PASS means no failures and no gaps.

Not yet checked: the quality of creative recommendations and of proposed or analysed A/B comparisons, and whether the model-extracted terms (values, block rules) mean what the question meant. The evaluator reimplements the cap and cutoff rules, so a wrong reading of the data would appear in both places.

Gaps: request appears to ask for a test or creative idea (keyword match); ou (22); request lists fixed booking options with their own projected counts; n (2)

### case_36 - PASS
Checked evidence (6 cited sources, none after 2026-12-16), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_37 - PASS
Checked evidence (11 cited sources, none after 2026-10-15), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $30 unallocated while ad_97/scope_655 passes with $30 of room (may be intended, for example a complete-block rule)

### case_38 - PASS
Checked evidence (6 cited sources, none after 2026-12-20), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_41 - PASS
Checked evidence (7 cited sources, none after 2026-12-12), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_43 - PASS
Checked evidence (7 cited sources, none after 2026-03-24), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_44 - PASS
Checked evidence (6 cited sources, none after 2026-12-16), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_46 - PASS
Checked evidence (6 cited sources, none after 2026-04-11), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_47 - PASS
Checked evidence (7 cited sources, none after 2026-04-10), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_48 - PASS
Checked evidence (7 cited sources, none after 2026-01-16), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_49 - PASS
Checked evidence (6 cited sources, none after 2026-05-22), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_50 - PASS
Checked evidence (10 cited sources, none after 2026-01-27), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_52 - PASS
Checked evidence (11 cited sources, none after 2026-05-22), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_54 - PASS
Checked evidence (8 cited sources, none after 2026-03-26), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $10 unallocated while ad_42/scope_336 passes with $10 of room (may be intended, for example a complete-block rule)

### case_55 - PASS_WITH_GAPS
Checked evidence (7 cited sources, none after 2026-08-19), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $60 unallocated while ad_46/scope_338 passes with $60 of room (may be intended, for example a complete-block rule)
- GAP [gap] request appears to ask for a test or creative idea (keyword match); output has none

### case_57 - PASS
Checked evidence (6 cited sources, none after 2026-03-15), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_58 - PASS
Checked evidence (9 cited sources, none after 2026-08-28), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_59 - PASS
Checked evidence (8 cited sources, none after 2026-07-24), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_60 - PASS
Checked evidence (6 cited sources, none after 2026-05-23), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_61 - PASS
Checked evidence (6 cited sources, none after 2026-09-17), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_62 - PASS
Checked evidence (8 cited sources, none after 2026-10-07), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_63 - PASS
Checked evidence (8 cited sources, none after 2026-03-13), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $14 unallocated while ad_29/scope_345 passes with $14 of room (may be intended, for example a complete-block rule)

### case_64 - PASS
Checked evidence (6 cited sources, none after 2026-08-27), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_65 - PASS
Checked evidence (6 cited sources, none after 2026-04-09), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_67 - PASS
Checked evidence (6 cited sources, none after 2026-06-19), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_68 - PASS
Checked evidence (6 cited sources, none after 2026-09-27), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_70 - PASS
Checked evidence (7 cited sources, none after 2026-09-23), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_71 - PASS
Checked evidence (15 cited sources, none after 2026-07-16), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_72 - PASS
Checked evidence (6 cited sources, none after 2026-11-21), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_73 - PASS
Checked evidence (6 cited sources, none after 2026-10-10), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_74 - PASS
Checked evidence (7 cited sources, none after 2026-05-05), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_75 - PASS
Checked evidence (8 cited sources, none after 2026-01-15), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_76 - PASS
Checked evidence (6 cited sources, none after 2026-12-11), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_77 - PASS
Checked evidence (7 cited sources, none after 2026-08-22), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_78 - PASS
Checked evidence (9 cited sources, none after 2026-09-25), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_80 - PASS
Checked evidence (7 cited sources, none after 2026-10-24), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_81 - PASS
Checked evidence (7 cited sources, none after 2026-06-17), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_82 - PASS
Checked evidence (9 cited sources, none after 2026-10-06), reasoning (2 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_83 - PASS_WITH_GAPS
Checked evidence (7 cited sources, none after 2026-04-22), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).
- GAP [gap] request appears to ask for a test or creative idea (keyword match); output has none

### case_85 - PASS
Checked evidence (7 cited sources, none after 2026-10-17), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_86 - PASS
Checked evidence (15 cited sources, none after 2026-05-07), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_87 - PASS
Checked evidence (7 cited sources, none after 2026-06-02), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_88 - PASS
Checked evidence (10 cited sources, none after 2026-01-27), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_89 - PASS
Checked evidence (7 cited sources, none after 2026-05-16), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_90 - PASS
Checked evidence (6 cited sources, none after 2026-12-19), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_91 - PASS
Checked evidence (10 cited sources, none after 2026-04-07), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_93 - PASS
Checked evidence (9 cited sources, none after 2026-11-06), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_94 - PASS
Checked evidence (6 cited sources, none after 2026-05-22), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_99 - PASS
Checked evidence (6 cited sources, none after 2026-12-20), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_100 - PASS
Checked evidence (11 cited sources, none after 2026-05-05), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_101 - PASS
Checked evidence (8 cited sources, none after 2026-07-24), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_102 - PASS
Checked evidence (7 cited sources, none after 2026-06-02), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_103 - PASS_WITH_GAPS
Checked evidence (8 cited sources, none after 2026-01-15), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).
- GAP [gap] request appears to ask for a test or creative idea (keyword match); output has none

### case_106 - PASS
Checked evidence (6 cited sources, none after 2026-07-18), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_107 - PASS
Checked evidence (9 cited sources, none after 2026-03-27), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_109 - PASS_WITH_GAPS
Checked evidence (7 cited sources, none after 2026-04-07), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).
- GAP [gap] request appears to ask for a test or creative idea (keyword match); output has none

### case_111 - PASS
Checked evidence (6 cited sources, none after 2026-11-15), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_112 - PASS
Checked evidence (7 cited sources, none after 2026-11-20), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_113 - PASS
Checked evidence (10 cited sources, none after 2026-04-07), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_114 - PASS
Checked evidence (7 cited sources, none after 2026-07-01), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_115 - PASS
Checked evidence (8 cited sources, none after 2026-12-17), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_116 - PASS
Checked evidence (6 cited sources, none after 2026-05-23), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_117 - PASS
Checked evidence (10 cited sources, none after 2026-12-12), reasoning (4 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_118 - PASS
Checked evidence (7 cited sources, none after 2026-11-04), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_119 - PASS_WITH_GAPS
Checked evidence (7 cited sources, none after 2026-01-13), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).
- GAP [gap] request appears to ask for a test or creative idea (keyword match); output has none

### case_121 - PASS
Checked evidence (10 cited sources, none after 2026-09-23), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_122 - PASS
Checked evidence (10 cited sources, none after 2026-07-22), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_123 - PASS
Checked evidence (7 cited sources, none after 2026-07-25), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_124 - PASS_WITH_GAPS
Checked evidence (7 cited sources, none after 2026-02-04), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $73 unallocated while ad_113/scope_381 passes with $73 of room (may be intended, for example a complete-block rule)
- GAP [gap] request appears to ask for a test or creative idea (keyword match); output has none

### case_126 - PASS
Checked evidence (15 cited sources, none after 2026-02-06), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_127 - PASS
Checked evidence (15 cited sources, none after 2026-03-13), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_128 - PASS
Checked evidence (7 cited sources, none after 2026-12-19), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_129 - PASS
Checked evidence (7 cited sources, none after 2026-02-18), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_131 - PASS
Checked evidence (6 cited sources, none after 2026-12-20), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_132 - PASS
Checked evidence (6 cited sources, none after 2026-12-18), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_133 - PASS
Checked evidence (6 cited sources, none after 2026-01-17), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_134 - PASS
Checked evidence (7 cited sources, none after 2026-12-12), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_135 - PASS
Checked evidence (6 cited sources, none after 2026-04-09), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_138 - PASS
Checked evidence (10 cited sources, none after 2026-12-09), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_139 - PASS
Checked evidence (7 cited sources, none after 2026-03-24), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_140 - PASS
Checked evidence (6 cited sources, none after 2026-02-08), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_141 - PASS
Checked evidence (6 cited sources, none after 2026-07-26), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_142 - PASS
Checked evidence (6 cited sources, none after 2026-05-09), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_143 - PASS
Checked evidence (9 cited sources, none after 2026-02-04), reasoning (2 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_145 - PASS
Checked evidence (8 cited sources, none after 2026-09-25), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_147 - PASS
Checked evidence (6 cited sources, none after 2026-01-17), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_148 - PASS
Checked evidence (8 cited sources, none after 2026-08-20), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_149 - PASS
Checked evidence (7 cited sources, none after 2026-08-25), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_150 - PASS
Checked evidence (11 cited sources, none after 2026-12-17), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $28 unallocated while ad_51/scope_723 passes with $28 of room (may be intended, for example a complete-block rule)

### case_151 - PASS
Checked evidence (6 cited sources, none after 2026-06-21), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_152 - PASS
Checked evidence (6 cited sources, none after 2026-05-17), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_153 - PASS
Checked evidence (10 cited sources, none after 2026-01-13), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_155 - PASS
Checked evidence (6 cited sources, none after 2026-06-19), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_156 - PASS
Checked evidence (11 cited sources, none after 2026-12-17), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $28 unallocated while ad_11/scope_725 passes with $28 of room (may be intended, for example a complete-block rule)

### case_157 - PASS
Checked evidence (6 cited sources, none after 2026-10-16), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_158 - PASS
Checked evidence (6 cited sources, none after 2026-06-17), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_160 - PASS
Checked evidence (6 cited sources, none after 2026-12-13), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_161 - PASS
Checked evidence (9 cited sources, none after 2026-09-26), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_162 - PASS
Checked evidence (8 cited sources, none after 2026-04-24), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_164 - PASS
Checked evidence (6 cited sources, none after 2026-01-29), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_165 - PASS
Checked evidence (9 cited sources, none after 2026-10-06), reasoning (2 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_166 - PASS
Checked evidence (7 cited sources, none after 2026-02-07), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_168 - PASS_WITH_GAPS
Checked evidence (7 cited sources, none after 2026-03-11), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).
- GAP [gap] request appears to ask for a test or creative idea (keyword match); output has none

### case_169 - PASS
Checked evidence (10 cited sources, none after 2026-08-22), reasoning (4 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_170 - PASS
Checked evidence (6 cited sources, none after 2026-10-25), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_171 - PASS
Checked evidence (6 cited sources, none after 2026-12-18), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_172 - PASS_WITH_GAPS
Checked evidence (7 cited sources, none after 2026-04-22), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $78 unallocated while ad_75/scope_406 passes with $78 of room (may be intended, for example a complete-block rule)
- GAP [gap] request appears to ask for a test or creative idea (keyword match); output has none

### case_173 - PASS
Checked evidence (6 cited sources, none after 2026-12-19), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_175 - PASS
Checked evidence (6 cited sources, none after 2026-11-14), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_176 - PASS
Checked evidence (6 cited sources, none after 2026-03-28), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_177 - PASS
Checked evidence (7 cited sources, none after 2026-12-16), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_178 - PASS
Checked evidence (10 cited sources, none after 2026-08-22), reasoning (4 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_179 - PASS
Checked evidence (6 cited sources, none after 2026-12-20), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_180 - PASS
Checked evidence (6 cited sources, none after 2026-12-20), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_182 - PASS
Checked evidence (10 cited sources, none after 2026-01-13), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_183 - PASS
Checked evidence (10 cited sources, none after 2026-12-19), reasoning (4 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_184 - PASS
Checked evidence (7 cited sources, none after 2026-04-25), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_188 - PASS
Checked evidence (8 cited sources, none after 2026-05-15), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_189 - PASS
Checked evidence (6 cited sources, none after 2026-11-13), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_190 - PASS
Checked evidence (6 cited sources, none after 2026-07-26), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_191 - PASS
Checked evidence (8 cited sources, none after 2026-07-15), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_192 - PASS
Checked evidence (15 cited sources, none after 2026-07-16), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_193 - PASS
Checked evidence (6 cited sources, none after 2026-07-26), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_195 - PASS
Checked evidence (11 cited sources, none after 2026-05-05), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_196 - PASS
Checked evidence (7 cited sources, none after 2026-07-04), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_197 - PASS
Checked evidence (8 cited sources, none after 2026-04-24), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $13 unallocated while ad_75/scope_417 passes with $13 of room (may be intended, for example a complete-block rule)

### case_198 - PASS
Checked evidence (6 cited sources, none after 2026-07-05), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_199 - PASS
Checked evidence (6 cited sources, none after 2026-12-18), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_200 - PASS
Checked evidence (7 cited sources, none after 2026-07-04), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_201 - PASS
Checked evidence (11 cited sources, none after 2026-03-25), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $45 unallocated while ad_42/scope_760 passes with $45 of room (may be intended, for example a complete-block rule)

### case_202 - PASS
Checked evidence (6 cited sources, none after 2026-12-18), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_205 - PASS
Checked evidence (11 cited sources, none after 2026-09-15), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_207 - PASS
Checked evidence (9 cited sources, none after 2026-08-25), reasoning (2 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_208 - PASS
Checked evidence (10 cited sources, none after 2026-03-14), reasoning (4 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_209 - PASS
Checked evidence (6 cited sources, none after 2026-01-15), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_210 - PASS_WITH_GAPS
Checked evidence (7 cited sources, none after 2026-10-06), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).
- GAP [gap] request appears to ask for a test or creative idea (keyword match); output has none

### case_211 - PASS
Checked evidence (10 cited sources, none after 2026-12-19), reasoning (4 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_212 - PASS
Checked evidence (11 cited sources, none after 2026-06-18), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $43 unallocated while ad_124/scope_772 passes with $43 of room (may be intended, for example a complete-block rule)

### case_213 - PASS
Checked evidence (6 cited sources, none after 2026-04-10), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_214 - PASS
Checked evidence (6 cited sources, none after 2026-11-20), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_215 - PASS
Checked evidence (6 cited sources, none after 2026-07-04), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_216 - PASS
Checked evidence (15 cited sources, none after 2026-03-26), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_217 - PASS
Checked evidence (6 cited sources, none after 2026-08-29), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_218 - PASS
Checked evidence (6 cited sources, none after 2026-07-05), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_219 - PASS
Checked evidence (9 cited sources, none after 2026-06-05), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_221 - PASS
Checked evidence (9 cited sources, none after 2026-11-11), reasoning (2 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_222 - PASS
Checked evidence (7 cited sources, none after 2026-12-19), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_224 - PASS
Checked evidence (11 cited sources, none after 2026-10-14), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_225 - PASS
Checked evidence (7 cited sources, none after 2026-05-19), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_226 - PASS
Checked evidence (6 cited sources, none after 2026-04-26), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_227 - PASS
Checked evidence (7 cited sources, none after 2026-06-17), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_228 - PASS
Checked evidence (15 cited sources, none after 2026-02-06), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_229 - PASS
Checked evidence (6 cited sources, none after 2026-12-13), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_231 - PASS
Checked evidence (6 cited sources, none after 2026-02-22), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_232 - PASS_WITH_GAPS
Checked evidence (7 cited sources, none after 2026-07-22), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).
- GAP [gap] request appears to ask for a test or creative idea (keyword match); output has none

### case_233 - PASS
Checked evidence (10 cited sources, none after 2026-03-11), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_234 - PASS
Checked evidence (10 cited sources, none after 2026-02-07), reasoning (4 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_235 - PASS_WITH_GAPS
Checked evidence (7 cited sources, none after 2026-01-13), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).
- GAP [gap] request appears to ask for a test or creative idea (keyword match); output has none

### case_236 - PASS
Checked evidence (8 cited sources, none after 2026-06-04), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_237 - PASS
Checked evidence (8 cited sources, none after 2026-12-11), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_238 - PASS
Checked evidence (7 cited sources, none after 2026-10-14), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_240 - PASS
Checked evidence (6 cited sources, none after 2026-10-10), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_241 - PASS
Checked evidence (9 cited sources, none after 2026-02-20), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_242 - PASS
Checked evidence (6 cited sources, none after 2026-10-16), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_243 - PASS
Checked evidence (6 cited sources, none after 2026-06-21), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_244 - PASS
Checked evidence (7 cited sources, none after 2026-02-21), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_245 - PASS
Checked evidence (8 cited sources, none after 2026-05-15), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_246 - PASS
Checked evidence (15 cited sources, none after 2026-10-08), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_247 - PASS
Checked evidence (8 cited sources, none after 2026-08-27), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $13 unallocated while ad_131/scope_451 passes with $13 of room (may be intended, for example a complete-block rule)

### case_249 - PASS
Checked evidence (15 cited sources, none after 2026-06-05), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_250 - PASS
Checked evidence (7 cited sources, none after 2026-01-16), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_251 - PASS
Checked evidence (7 cited sources, none after 2026-05-08), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_253 - PASS
Checked evidence (7 cited sources, none after 2026-12-16), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_254 - PASS
Checked evidence (7 cited sources, none after 2026-05-05), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_255 - PASS
Checked evidence (6 cited sources, none after 2026-04-10), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_256 - PASS
Checked evidence (11 cited sources, none after 2026-11-18), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $25 unallocated while ad_85/scope_800 passes with $25 of room (may be intended, for example a complete-block rule)

### case_257 - PASS
Checked evidence (6 cited sources, none after 2026-09-17), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_258 - PASS
Checked evidence (11 cited sources, none after 2026-10-22), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $35 unallocated while ad_107/scope_802 passes with $35 of room (may be intended, for example a complete-block rule)

### case_260 - PASS_WITH_GAPS
Checked evidence (7 cited sources, none after 2026-08-19), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).
- GAP [gap] request appears to ask for a test or creative idea (keyword match); output has none

### case_261 - PASS
Checked evidence (11 cited sources, none after 2026-01-28), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $25 unallocated while ad_01/scope_804 passes with $25 of room (may be intended, for example a complete-block rule)

### case_263 - PASS_WITH_GAPS
Checked evidence (7 cited sources, none after 2026-04-07), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).
- GAP [gap] request appears to ask for a test or creative idea (keyword match); output has none

### case_264 - PASS
Checked evidence (9 cited sources, none after 2026-02-18), reasoning (2 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_265 - PASS
Checked evidence (11 cited sources, none after 2026-05-14), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $40 unallocated while ad_34/scope_808 passes with $40 of room (may be intended, for example a complete-block rule)

### case_266 - PASS
Checked evidence (11 cited sources, none after 2026-01-14), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $30 unallocated while ad_55/scope_810 passes with $30 of room (may be intended, for example a complete-block rule)

### case_267 - PASS
Checked evidence (6 cited sources, none after 2026-08-21), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_268 - PASS
Checked evidence (15 cited sources, none after 2026-11-13), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_270 - PASS
Checked evidence (10 cited sources, none after 2026-07-25), reasoning (4 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_272 - PASS
Checked evidence (6 cited sources, none after 2026-12-18), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_273 - PASS
Checked evidence (6 cited sources, none after 2026-12-20), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_274 - PASS
Checked evidence (6 cited sources, none after 2026-01-31), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_275 - PASS
Checked evidence (6 cited sources, none after 2026-04-26), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_276 - PASS
Checked evidence (6 cited sources, none after 2026-08-21), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_277 - PASS
Checked evidence (6 cited sources, none after 2026-11-15), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_281 - PASS_WITH_GAPS
Checked evidence (7 cited sources, none after 2026-10-06), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).
- GAP [gap] request appears to ask for a test or creative idea (keyword match); output has none

### case_282 - PASS
Checked evidence (8 cited sources, none after 2026-05-15), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_283 - PASS
Checked evidence (6 cited sources, none after 2026-03-28), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_285 - PASS
Checked evidence (6 cited sources, none after 2026-06-21), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_287 - PASS
Checked evidence (6 cited sources, none after 2026-05-23), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_288 - PASS
Checked evidence (6 cited sources, none after 2026-03-15), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_289 - PASS
Checked evidence (10 cited sources, none after 2026-10-09), reasoning (4 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_290 - PASS
Checked evidence (8 cited sources, none after 2026-05-06), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_291 - PASS
Checked evidence (8 cited sources, none after 2026-05-07), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_293 - PASS_WITH_GAPS
Checked evidence (10 cited sources, none after 2026-06-02), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).
- GAP [gap] request lists fixed booking options with their own projected counts; not handled in this version

### case_294 - PASS
Checked evidence (7 cited sources, none after 2026-03-14), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_295 - PASS
Checked evidence (6 cited sources, none after 2026-01-30), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_296 - PASS
Checked evidence (6 cited sources, none after 2026-06-17), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_297 - PASS
Checked evidence (10 cited sources, none after 2026-05-08), reasoning (4 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_298 - PASS
Checked evidence (7 cited sources, none after 2026-05-13), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_299 - PASS
Checked evidence (6 cited sources, none after 2026-10-10), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_300 - PASS
Checked evidence (6 cited sources, none after 2026-10-25), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_302 - PASS
Checked evidence (7 cited sources, none after 2026-07-17), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_303 - PASS
Checked evidence (8 cited sources, none after 2026-05-15), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_304 - PASS
Checked evidence (6 cited sources, none after 2026-06-19), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_305 - PASS
Checked evidence (9 cited sources, none after 2026-01-29), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_306 - PASS
Checked evidence (6 cited sources, none after 2026-09-19), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_307 - PASS
Checked evidence (8 cited sources, none after 2026-03-26), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $9 unallocated while ad_41/scope_480 passes with $9 of room (may be intended, for example a complete-block rule)

### case_308 - PASS
Checked evidence (8 cited sources, none after 2026-08-27), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $8 unallocated while ad_132/scope_482 passes with $8 of room (may be intended, for example a complete-block rule)

### case_309 - PASS
Checked evidence (6 cited sources, none after 2026-11-08), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_311 - PASS
Checked evidence (7 cited sources, none after 2026-08-25), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_312 - PASS
Checked evidence (8 cited sources, none after 2026-12-17), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_313 - PASS
Checked evidence (11 cited sources, none after 2026-07-01), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_314 - PASS
Checked evidence (6 cited sources, none after 2026-11-15), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_315 - PASS
Checked evidence (7 cited sources, none after 2026-07-14), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_316 - PASS
Checked evidence (8 cited sources, none after 2026-02-21), reasoning (3 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_317 - PASS
Checked evidence (7 cited sources, none after 2026-03-14), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_318 - PASS
Checked evidence (7 cited sources, none after 2026-11-07), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_319 - PASS
Checked evidence (11 cited sources, none after 2026-11-04), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_320 - PASS
Checked evidence (11 cited sources, none after 2026-07-14), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_322 - PASS
Checked evidence (6 cited sources, none after 2026-07-26), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_323 - PASS
Checked evidence (6 cited sources, none after 2026-01-29), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_325 - PASS
Checked evidence (6 cited sources, none after 2026-08-23), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_326 - PASS
Checked evidence (6 cited sources, none after 2026-04-09), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_327 - PASS
Checked evidence (7 cited sources, none after 2026-11-17), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_328 - PASS
Checked evidence (11 cited sources, none after 2026-07-14), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_329 - PASS
Checked evidence (6 cited sources, none after 2026-05-21), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_330 - PASS
Checked evidence (11 cited sources, none after 2026-12-10), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $33 unallocated while ad_23/scope_848 passes with $33 of room (may be intended, for example a complete-block rule)

### case_331 - PASS
Checked evidence (6 cited sources, none after 2026-11-21), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_332 - PASS
Checked evidence (9 cited sources, none after 2026-08-19), reasoning (2 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_333 - PASS
Checked evidence (9 cited sources, none after 2026-05-19), reasoning (2 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_334 - PASS
Checked evidence (11 cited sources, none after 2026-12-10), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $33 unallocated while ad_21/scope_850 passes with $33 of room (may be intended, for example a complete-block rule)

### case_335 - PASS
Checked evidence (8 cited sources, none after 2026-05-14), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_336 - PASS
Checked evidence (6 cited sources, none after 2026-09-19), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_337 - PASS
Checked evidence (7 cited sources, none after 2026-02-21), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_339 - PASS
Checked evidence (6 cited sources, none after 2026-12-18), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_340 - PASS
Checked evidence (10 cited sources, none after 2026-02-07), reasoning (4 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_342 - PASS
Checked evidence (10 cited sources, none after 2026-07-25), reasoning (4 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_343 - PASS
Checked evidence (8 cited sources, none after 2026-07-03), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_346 - PASS
Checked evidence (8 cited sources, none after 2026-09-25), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_347 - PASS
Checked evidence (7 cited sources, none after 2026-11-07), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_348 - PASS
Checked evidence (7 cited sources, none after 2026-05-13), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_349 - PASS
Checked evidence (6 cited sources, none after 2026-02-20), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_350 - PASS
Checked evidence (6 cited sources, none after 2026-07-05), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_351 - PASS
Checked evidence (6 cited sources, none after 2026-11-07), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_352 - PASS
Checked evidence (10 cited sources, none after 2026-03-11), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_353 - PASS
Checked evidence (11 cited sources, none after 2026-10-22), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $35 unallocated while ad_108/scope_867 passes with $35 of room (may be intended, for example a complete-block rule)

### case_354 - PASS
Checked evidence (6 cited sources, none after 2026-01-17), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_355 - PASS
Checked evidence (9 cited sources, none after 2026-11-14), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_358 - PASS
Checked evidence (6 cited sources, none after 2026-11-13), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_359 - PASS
Checked evidence (6 cited sources, none after 2026-07-18), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_360 - PASS
Checked evidence (6 cited sources, none after 2026-12-20), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_361 - PASS
Checked evidence (6 cited sources, none after 2026-11-21), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_362 - PASS
Checked evidence (6 cited sources, none after 2026-11-07), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_364 - PASS
Checked evidence (6 cited sources, none after 2026-06-21), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_365 - PASS
Checked evidence (8 cited sources, none after 2026-05-06), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_366 - PASS_WITH_GAPS
Checked evidence (7 cited sources, none after 2026-03-11), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).
- GAP [gap] request appears to ask for a test or creative idea (keyword match); output has none

### case_367 - PASS
Checked evidence (8 cited sources, none after 2026-06-03), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_370 - PASS
Checked evidence (8 cited sources, none after 2026-03-25), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_371 - PASS
Checked evidence (6 cited sources, none after 2026-04-26), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_372 - PASS
Checked evidence (6 cited sources, none after 2026-07-17), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_374 - PASS
Checked evidence (10 cited sources, none after 2026-05-13), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_375 - PASS
Checked evidence (9 cited sources, none after 2026-02-04), reasoning (2 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_376 - PASS
Checked evidence (15 cited sources, none after 2026-10-23), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_377 - PASS
Checked evidence (6 cited sources, none after 2026-06-06), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_378 - PASS
Checked evidence (7 cited sources, none after 2026-07-25), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_379 - PASS
Checked evidence (15 cited sources, none after 2026-10-08), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_380 - PASS
Checked evidence (6 cited sources, none after 2026-12-11), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_382 - PASS
Checked evidence (6 cited sources, none after 2026-10-23), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_383 - PASS
Checked evidence (9 cited sources, none after 2026-11-17), reasoning (2 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_384 - PASS
Checked evidence (6 cited sources, none after 2026-09-27), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_385 - PASS
Checked evidence (8 cited sources, none after 2026-10-15), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_386 - PASS
Checked evidence (9 cited sources, none after 2026-10-21), reasoning (2 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_387 - PASS
Checked evidence (6 cited sources, none after 2026-07-04), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_388 - PASS
Checked evidence (9 cited sources, none after 2026-11-19), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_389 - PASS
Checked evidence (6 cited sources, none after 2026-01-15), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_390 - PASS
Checked evidence (7 cited sources, none after 2026-07-14), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_391 - PASS
Checked evidence (15 cited sources, none after 2026-07-03), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_392 - PASS
Checked evidence (9 cited sources, none after 2026-02-18), reasoning (2 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_393 - PASS
Checked evidence (7 cited sources, none after 2026-01-30), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_394 - PASS
Checked evidence (15 cited sources, none after 2026-06-05), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_395 - PASS
Checked evidence (6 cited sources, none after 2026-11-21), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_396 - PASS
Checked evidence (11 cited sources, none after 2026-08-20), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $25 unallocated while ad_47/scope_898 passes with $25 of room (may be intended, for example a complete-block rule)

### case_397 - PASS
Checked evidence (15 cited sources, none after 2026-05-07), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_398 - PASS
Checked evidence (8 cited sources, none after 2026-10-07), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_399 - PASS
Checked evidence (7 cited sources, none after 2026-06-20), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_400 - PASS
Checked evidence (8 cited sources, none after 2026-08-20), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_401 - PASS
Checked evidence (9 cited sources, none after 2026-08-19), reasoning (2 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_402 - PASS
Checked evidence (11 cited sources, none after 2026-12-16), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_404 - PASS
Checked evidence (11 cited sources, none after 2026-12-16), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_406 - PASS_WITH_GAPS
Checked evidence (7 cited sources, none after 2026-02-04), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).
- GAP [gap] request appears to ask for a test or creative idea (keyword match); output has none

### case_407 - PASS
Checked evidence (6 cited sources, none after 2026-12-18), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_408 - PASS
Checked evidence (6 cited sources, none after 2026-02-08), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_409 - PASS
Checked evidence (9 cited sources, none after 2026-01-29), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_411 - PASS
Checked evidence (7 cited sources, none after 2026-11-20), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_412 - PASS
Checked evidence (9 cited sources, none after 2026-06-05), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_413 - PASS
Checked evidence (6 cited sources, none after 2026-05-09), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_414 - PASS
Checked evidence (10 cited sources, none after 2026-09-23), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_415 - PASS
Checked evidence (7 cited sources, none after 2026-12-19), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_416 - PASS
Checked evidence (9 cited sources, none after 2026-10-21), reasoning (2 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_417 - PASS
Checked evidence (6 cited sources, none after 2026-02-22), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_418 - PASS
Checked evidence (7 cited sources, none after 2026-05-19), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_419 - PASS
Checked evidence (11 cited sources, none after 2026-01-28), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $25 unallocated while ad_05/scope_906 passes with $25 of room (may be intended, for example a complete-block rule)

### case_421 - PASS
Checked evidence (7 cited sources, none after 2026-02-18), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_422 - PASS
Checked evidence (7 cited sources, none after 2026-01-27), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_423 - PASS
Checked evidence (8 cited sources, none after 2026-09-16), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_424 - PASS
Checked evidence (7 cited sources, none after 2026-08-22), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_425 - PASS
Checked evidence (6 cited sources, none after 2026-10-18), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_426 - PASS
Checked evidence (10 cited sources, none after 2026-12-09), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_427 - PASS
Checked evidence (7 cited sources, none after 2026-10-09), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_429 - PASS
Checked evidence (5 cited sources, none after 2026-10-23), reasoning (2 metric entries recomputed from cited reports), decision (0 allocations against eligibility, caps, secondary limit, budget).

### case_430 - PASS
Checked evidence (11 cited sources, none after 2026-12-17), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $38 unallocated while ad_68/scope_913 passes with $38 of room (may be intended, for example a complete-block rule)

### case_431 - PASS
Checked evidence (6 cited sources, none after 2026-02-20), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_432 - PASS_WITH_GAPS
Checked evidence (7 cited sources, none after 2026-12-09), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).
- GAP [gap] request appears to ask for a test or creative idea (keyword match); output has none

### case_433 - PASS_WITH_GAPS
Checked evidence (6 cited sources, none after 2026-02-22), reasoning (1 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).
- GAP [gap] request appears to ask for a test or creative idea (keyword match); output has none

### case_434 - PASS
Checked evidence (6 cited sources, none after 2026-09-18), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_435 - PASS
Checked evidence (15 cited sources, none after 2026-07-03), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_436 - PASS
Checked evidence (8 cited sources, none after 2026-12-17), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_437 - PASS
Checked evidence (7 cited sources, none after 2026-05-08), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_438 - PASS
Checked evidence (7 cited sources, none after 2026-04-10), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_440 - PASS
Checked evidence (8 cited sources, none after 2026-03-13), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $7 unallocated while ad_28/scope_556 passes with $7 of room (may be intended, for example a complete-block rule)

### case_441 - PASS
Checked evidence (11 cited sources, none after 2026-08-20), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $25 unallocated while ad_46/scope_921 passes with $25 of room (may be intended, for example a complete-block rule)

### case_442 - PASS_WITH_GAPS
Checked evidence (10 cited sources, none after 2026-06-02), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).
- GAP [gap] request lists fixed booking options with their own projected counts; not handled in this version

### case_443 - PASS
Checked evidence (8 cited sources, none after 2026-09-16), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_444 - PASS
Checked evidence (11 cited sources, none after 2026-11-18), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $25 unallocated while ad_86/scope_925 passes with $25 of room (may be intended, for example a complete-block rule)

### case_446 - PASS
Checked evidence (10 cited sources, none after 2026-07-22), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_447 - PASS
Checked evidence (6 cited sources, none after 2026-01-30), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_448 - PASS
Checked evidence (6 cited sources, none after 2026-10-18), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_449 - PASS
Checked evidence (9 cited sources, none after 2026-09-26), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_450 - PASS
Checked evidence (10 cited sources, none after 2026-05-08), reasoning (4 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_451 - PASS
Checked evidence (6 cited sources, none after 2026-12-18), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_452 - PASS
Checked evidence (6 cited sources, none after 2026-05-21), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_453 - PASS
Checked evidence (6 cited sources, none after 2026-10-18), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_454 - PASS
Checked evidence (9 cited sources, none after 2026-11-06), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_455 - PASS
Checked evidence (9 cited sources, none after 2026-11-19), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_456 - PASS
Checked evidence (15 cited sources, none after 2026-03-26), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_457 - PASS
Checked evidence (11 cited sources, none after 2026-05-22), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_458 - PASS
Checked evidence (7 cited sources, none after 2026-12-19), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_459 - PASS
Checked evidence (7 cited sources, none after 2026-02-22), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $30 unallocated while ad_25/scope_1306 passes with $30 of room (may be intended, for example a complete-block rule)

### case_460 - PASS
Checked evidence (10 cited sources, none after 2026-06-20), reasoning (4 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_461 - PASS
Checked evidence (6 cited sources, none after 2026-10-18), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_462 - PASS
Checked evidence (8 cited sources, none after 2026-12-17), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_463 - PASS
Checked evidence (11 cited sources, none after 2026-09-24), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $28 unallocated while ad_93/scope_940 passes with $28 of room (may be intended, for example a complete-block rule)

### case_464 - PASS
Checked evidence (6 cited sources, none after 2026-12-19), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_465 - PASS
Checked evidence (11 cited sources, none after 2026-11-04), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_466 - PASS
Checked evidence (6 cited sources, none after 2026-12-20), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_467 - PASS
Checked evidence (8 cited sources, none after 2026-06-03), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_468 - PASS
Checked evidence (8 cited sources, none after 2026-06-18), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_469 - PASS
Checked evidence (6 cited sources, none after 2026-11-08), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_470 - PASS
Checked evidence (7 cited sources, none after 2026-07-24), reasoning (2 metric entries recomputed from cited reports), decision (0 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $135 unallocated while ad_101/scope_564 passes with $135 of room (may be intended, for example a complete-block rule)

### case_471 - PASS
Checked evidence (7 cited sources, none after 2026-05-16), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_472 - PASS
Checked evidence (11 cited sources, none after 2026-12-17), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $28 unallocated while ad_50/scope_949 passes with $28 of room (may be intended, for example a complete-block rule)

### case_473 - PASS
Checked evidence (8 cited sources, none after 2026-11-05), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_474 - PASS
Checked evidence (7 cited sources, none after 2026-06-20), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_477 - PASS
Checked evidence (8 cited sources, none after 2026-06-04), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $14 unallocated while ad_13/scope_568 passes with $14 of room (may be intended, for example a complete-block rule)

### case_479 - PASS
Checked evidence (7 cited sources, none after 2026-07-17), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_480 - PASS
Checked evidence (8 cited sources, none after 2026-04-08), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_481 - PASS
Checked evidence (6 cited sources, none after 2026-10-25), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_482 - PASS_WITH_GAPS
Checked evidence (7 cited sources, none after 2026-07-22), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $68 unallocated while ad_102/scope_574 passes with $68 of room (may be intended, for example a complete-block rule)
- GAP [gap] request appears to ask for a test or creative idea (keyword match); output has none

### case_483 - PASS
Checked evidence (6 cited sources, none after 2026-12-20), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_484 - PASS
Checked evidence (6 cited sources, none after 2026-09-18), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_485 - PASS
Checked evidence (6 cited sources, none after 2026-08-23), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_486 - PASS
Checked evidence (7 cited sources, none after 2026-09-18), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_487 - PASS
Checked evidence (7 cited sources, none after 2026-01-27), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_488 - PASS
Checked evidence (8 cited sources, none after 2026-04-23), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_490 - PASS
Checked evidence (10 cited sources, none after 2026-04-22), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_491 - PASS
Checked evidence (6 cited sources, none after 2026-08-28), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_492 - PASS
Checked evidence (8 cited sources, none after 2026-06-18), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_494 - PASS
Checked evidence (6 cited sources, none after 2026-12-20), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_495 - PASS
Checked evidence (9 cited sources, none after 2026-08-25), reasoning (2 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_497 - PASS
Checked evidence (6 cited sources, none after 2026-02-08), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_498 - PASS
Checked evidence (7 cited sources, none after 2026-12-16), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_499 - PASS
Checked evidence (8 cited sources, none after 2026-03-25), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_500 - PASS
Checked evidence (9 cited sources, none after 2026-11-11), reasoning (2 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_501 - PASS
Checked evidence (7 cited sources, none after 2026-09-18), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_502 - PASS
Checked evidence (6 cited sources, none after 2026-01-31), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_503 - PASS
Checked evidence (7 cited sources, none after 2026-10-09), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_505 - PASS
Checked evidence (11 cited sources, none after 2026-07-15), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $40 unallocated while ad_118/scope_975 passes with $40 of room (may be intended, for example a complete-block rule)

### case_507 - PASS
Checked evidence (6 cited sources, none after 2026-11-08), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_510 - PASS
Checked evidence (6 cited sources, none after 2026-08-29), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_512 - PASS
Checked evidence (11 cited sources, none after 2026-12-17), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $28 unallocated while ad_09/scope_980 passes with $28 of room (may be intended, for example a complete-block rule)

### case_513 - PASS
Checked evidence (8 cited sources, none after 2026-07-24), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_514 - PASS
Checked evidence (8 cited sources, none after 2026-09-24), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_515 - PASS
Checked evidence (9 cited sources, none after 2026-05-19), reasoning (2 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_516 - PASS
Checked evidence (6 cited sources, none after 2026-12-18), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_517 - PASS
Checked evidence (6 cited sources, none after 2026-05-17), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_518 - PASS
Checked evidence (8 cited sources, none after 2026-05-07), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_519 - PASS
Checked evidence (8 cited sources, none after 2026-02-21), reasoning (3 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_520 - PASS
Checked evidence (8 cited sources, none after 2026-06-04), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $7 unallocated while ad_12/scope_596 passes with $7 of room (may be intended, for example a complete-block rule)

### case_521 - PASS
Checked evidence (6 cited sources, none after 2026-04-26), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_522 - PASS
Checked evidence (7 cited sources, none after 2026-09-23), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_523 - PASS
Checked evidence (9 cited sources, none after 2026-11-17), reasoning (2 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_525 - PASS_WITH_GAPS
Checked evidence (7 cited sources, none after 2026-10-21), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).
- GAP [gap] request appears to ask for a test or creative idea (keyword match); output has none

### case_526 - PASS
Checked evidence (11 cited sources, none after 2026-10-15), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $30 unallocated while ad_98/scope_990 passes with $30 of room (may be intended, for example a complete-block rule)

### case_528 - PASS
Checked evidence (7 cited sources, none after 2026-10-17), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_529 - PASS
Checked evidence (11 cited sources, none after 2026-09-24), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $28 unallocated while ad_92/scope_994 passes with $28 of room (may be intended, for example a complete-block rule)

### case_531 - PASS
Checked evidence (7 cited sources, none after 2026-10-24), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_532 - PASS
Checked evidence (6 cited sources, none after 2026-12-16), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_533 - PASS
Checked evidence (11 cited sources, none after 2026-03-24), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_534 - PASS
Checked evidence (6 cited sources, none after 2026-08-29), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_535 - PASS
Checked evidence (7 cited sources, none after 2026-09-15), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_536 - PASS
Checked evidence (15 cited sources, none after 2026-10-23), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_537 - PASS
Checked evidence (11 cited sources, none after 2026-01-14), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $30 unallocated while ad_54/scope_996 passes with $30 of room (may be intended, for example a complete-block rule)

### case_538 - PASS
Checked evidence (10 cited sources, none after 2026-12-12), reasoning (4 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_539 - PASS
Checked evidence (7 cited sources, none after 2026-01-30), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_541 - PASS
Checked evidence (9 cited sources, none after 2026-11-14), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_542 - PASS
Checked evidence (6 cited sources, none after 2026-10-25), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_543 - PASS
Checked evidence (6 cited sources, none after 2026-11-20), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_544 - PASS
Checked evidence (8 cited sources, none after 2026-07-15), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_545 - PASS
Checked evidence (7 cited sources, none after 2026-10-14), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_546 - PASS
Checked evidence (11 cited sources, none after 2026-03-12), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $38 unallocated while ad_28/scope_1008 passes with $38 of room (may be intended, for example a complete-block rule)

### case_547 - PASS
Checked evidence (10 cited sources, none after 2026-06-20), reasoning (4 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_548 - PASS
Checked evidence (6 cited sources, none after 2026-02-06), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_550 - PASS
Checked evidence (7 cited sources, none after 2026-12-19), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_551 - PASS
Checked evidence (6 cited sources, none after 2026-10-10), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_552 - PASS
Checked evidence (11 cited sources, none after 2026-09-16), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $35 unallocated while ad_64/scope_1013 passes with $35 of room (may be intended, for example a complete-block rule)

### case_553 - PASS
Checked evidence (6 cited sources, none after 2026-11-15), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_554 - PASS
Checked evidence (6 cited sources, none after 2026-02-06), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_555 - PASS
Checked evidence (7 cited sources, none after 2026-09-15), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_556 - PASS
Checked evidence (11 cited sources, none after 2026-03-12), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $38 unallocated while ad_29/scope_1015 passes with $38 of room (may be intended, for example a complete-block rule)

### case_557 - PASS
Checked evidence (8 cited sources, none after 2026-12-17), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_559 - PASS
Checked evidence (7 cited sources, none after 2026-12-16), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_561 - PASS
Checked evidence (7 cited sources, none after 2026-12-19), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_562 - PASS
Checked evidence (6 cited sources, none after 2026-01-17), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_565 - PASS
Checked evidence (9 cited sources, none after 2026-08-28), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_567 - PASS
Checked evidence (8 cited sources, none after 2026-11-05), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_568 - PASS
Checked evidence (7 cited sources, none after 2026-12-16), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_569 - PASS
Checked evidence (6 cited sources, none after 2026-12-16), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_570 - PASS
Checked evidence (8 cited sources, none after 2026-06-04), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_571 - PASS_WITH_GAPS
Checked evidence (7 cited sources, none after 2026-12-09), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).
- GAP [gap] request appears to ask for a test or creative idea (keyword match); output has none

### case_572 - PASS
Checked evidence (6 cited sources, none after 2026-08-27), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_573 - PASS
Checked evidence (6 cited sources, none after 2026-02-08), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_574 - PASS
Checked evidence (8 cited sources, none after 2026-05-14), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_575 - PASS
Checked evidence (11 cited sources, none after 2026-05-14), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $40 unallocated while ad_33/scope_1029 passes with $40 of room (may be intended, for example a complete-block rule)

### case_576 - PASS
Checked evidence (8 cited sources, none after 2026-04-08), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_577 - PASS
Checked evidence (6 cited sources, none after 2026-12-20), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_578 - PASS_WITH_GAPS
Checked evidence (7 cited sources, none after 2026-10-21), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $70 unallocated while ad_107/scope_632 passes with $70 of room (may be intended, for example a complete-block rule)
- GAP [gap] request appears to ask for a test or creative idea (keyword match); output has none

### case_579 - PASS
Checked evidence (9 cited sources, none after 2026-02-20), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_580 - PASS
Checked evidence (6 cited sources, none after 2026-07-05), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_581 - PASS
Checked evidence (6 cited sources, none after 2026-12-18), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_582 - PASS
Checked evidence (6 cited sources, none after 2026-05-23), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_584 - PASS
Checked evidence (11 cited sources, none after 2026-03-25), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $45 unallocated while ad_41/scope_1033 passes with $45 of room (may be intended, for example a complete-block rule)

### case_585 - PASS
Checked evidence (11 cited sources, none after 2026-07-15), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $40 unallocated while ad_117/scope_1035 passes with $40 of room (may be intended, for example a complete-block rule)

### case_586 - PASS
Checked evidence (8 cited sources, none after 2026-04-24), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $16 unallocated while ad_76/scope_638 passes with $16 of room (may be intended, for example a complete-block rule)

### case_587 - PASS
Checked evidence (6 cited sources, none after 2026-04-11), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_588 - PASS
Checked evidence (9 cited sources, none after 2026-09-25), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_589 - PASS
Checked evidence (8 cited sources, none after 2026-12-17), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_590 - PASS
Checked evidence (6 cited sources, none after 2026-08-29), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_591 - PASS
Checked evidence (11 cited sources, none after 2026-06-18), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $43 unallocated while ad_123/scope_1039 passes with $43 of room (may be intended, for example a complete-block rule)

### case_592 - PASS
Checked evidence (10 cited sources, none after 2026-04-22), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_593 - PASS
Checked evidence (6 cited sources, none after 2026-11-14), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_595 - PASS
Checked evidence (6 cited sources, none after 2026-05-21), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_596 - PASS
Checked evidence (9 cited sources, none after 2026-03-27), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_597 - PASS
Checked evidence (7 cited sources, none after 2026-12-16), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_598 - PASS
Checked evidence (10 cited sources, none after 2026-05-13), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_599 - PASS
Checked evidence (6 cited sources, none after 2026-04-09), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_600 - PASS
Checked evidence (11 cited sources, none after 2026-09-15), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_601 - PASS
Checked evidence (6 cited sources, none after 2026-06-06), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_602 - PASS
Checked evidence (6 cited sources, none after 2026-08-28), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_603 - PASS
Checked evidence (6 cited sources, none after 2026-12-19), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_604 - PASS
Checked evidence (6 cited sources, none after 2026-05-21), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_605 - PASS
Checked evidence (11 cited sources, none after 2026-12-17), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $38 unallocated while ad_67/scope_1053 passes with $38 of room (may be intended, for example a complete-block rule)

### case_606 - PASS
Checked evidence (6 cited sources, none after 2026-12-20), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_607 - PASS
Checked evidence (6 cited sources, none after 2026-11-08), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_608 - PASS
Checked evidence (10 cited sources, none after 2026-03-14), reasoning (4 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_609 - PASS
Checked evidence (7 cited sources, none after 2026-11-11), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_610 - PASS
Checked evidence (6 cited sources, none after 2026-06-19), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_611 - PASS
Checked evidence (10 cited sources, none after 2026-10-09), reasoning (4 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_612 - PASS
Checked evidence (15 cited sources, none after 2026-03-13), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_613 - PASS
Checked evidence (7 cited sources, none after 2026-02-07), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_614 - PASS
Checked evidence (8 cited sources, none after 2026-12-11), reasoning (2 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_617 - PASS
Checked evidence (8 cited sources, none after 2026-09-24), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_618 - PASS
Checked evidence (11 cited sources, none after 2026-03-24), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_619 - PASS
Checked evidence (7 cited sources, none after 2026-07-01), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_620 - PASS
Checked evidence (11 cited sources, none after 2026-09-16), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).
- NOTE [decision] $35 unallocated while ad_63/scope_1068 passes with $35 of room (may be intended, for example a complete-block rule)

### case_621 - PASS
Checked evidence (7 cited sources, none after 2026-11-17), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_622 - PASS
Checked evidence (8 cited sources, none after 2026-10-15), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_624 - PASS
Checked evidence (6 cited sources, none after 2026-07-17), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_625 - PASS
Checked evidence (8 cited sources, none after 2026-04-24), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_626 - PASS
Checked evidence (8 cited sources, none after 2026-07-03), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_627 - PASS
Checked evidence (15 cited sources, none after 2026-11-13), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_628 - PASS
Checked evidence (11 cited sources, none after 2026-07-01), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_629 - PASS
Checked evidence (8 cited sources, none after 2026-04-23), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_631 - PASS
Checked evidence (11 cited sources, none after 2026-10-14), reasoning (3 metric entries recomputed from cited reports), decision (2 allocations against eligibility, caps, secondary limit, budget).

### case_632 - PASS
Checked evidence (7 cited sources, none after 2026-04-25), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_634 - PASS
Checked evidence (7 cited sources, none after 2026-11-04), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_635 - PASS
Checked evidence (7 cited sources, none after 2026-11-11), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_638 - PASS
Checked evidence (9 cited sources, none after 2026-05-22), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_639 - PASS
Checked evidence (9 cited sources, none after 2026-05-22), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_640 - PASS
Checked evidence (7 cited sources, none after 2026-11-20), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_641 - PASS
Checked evidence (7 cited sources, none after 2026-11-20), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_642 - PASS
Checked evidence (7 cited sources, none after 2026-10-24), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).

### case_643 - PASS
Checked evidence (7 cited sources, none after 2026-10-24), reasoning (2 metric entries recomputed from cited reports), decision (1 allocations against eligibility, caps, secondary limit, budget).
