"""Pilot: two-axis mappings (word x meaning) with characteristics, for TA-012, TA-011, TA-018.
Characteristic values are Claude's readings of the quoted text (not yet reviewed). '?' = the quote does not say.
K = kind (what it is / what is passed); COV = coverage (set; only from definitions, not examples);
COND = conditions (set of flags; differences only where flags contradict); ATT = attribution / who answers."""
import csv, itertools, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P, O, C, PE, A, D, KEY, AID = 'person','org','community','persona','agent','device','key','aid'
ALL = {P,O,C,PE,A,D}
# contradictory condition flags (same 'group:' prefix, different value)
def contradict(a, b):
    ga = {f.split(':')[0]: f for f in a if ':' in f}; gb = {f.split(':')[0]: f for f in b if ':' in f}
    return sorted(g for g in ga if g in gb and ga[g] != gb[g])
Q = '?'
REF = {
 'TA-012': dict(term='dtg-cred-spec:verifiable-delegation-credential', words=('deleg',)),
 'TA-011': dict(term='dtg-vti-spec:principal', words=('principal',)),
 'TA-018': dict(term='w3c-cid-1.0:controller', words=('controller','control')),
}
V = {  # term_id: (K, COV, COND, ATT)
 # ---- TA-012 delegation. Reference: the Credentials VDC
 'dtg-cred-spec:verifiable-delegation-credential': ('act-in-name', ALL, {'mech:credential','bounded','time-limited','revocable'}, 'delegator'),
 'dtg-cred-spec:delegator': ('act-in-name', ALL, {'mech:credential'}, Q),
 'dtg-cred-spec:delegation': ('act-in-name', Q, {'hops:single','time-limited','countersigned'}, Q),
 'dtg-cred-spec:on-behalf-of': ('act-in-name', Q, Q, Q),
 'dtg-cred-spec:acting-for': ('act-in-name', Q, Q, Q),
 'dtg-vti-spec:delegate': ('permissions', {A,D}, {'mech:access-control-entry','ceiling'}, Q),
 'dtg-vti-spec:delegator': ('permissions', Q, {'ceiling'}, Q),
 'dtg-vti-spec:delegation': (Q, Q, Q, Q),
 'dtg-vti-spec:acting-for': ('key-use', {KEY}, Q, Q),
 'dtg-trust-tasks-spec:delegation': (Q, Q, Q, Q),
 'dtg-trust-tasks-registry:role-subject-or-delegate': ('permissions', Q, Q, Q),
 'dtg-trust-tasks-registry:role-identity-or-a-key-delegated-to-act-for-it': ('key-use', {KEY}, Q, Q),
 'dtg-zkp-spec:delegator': ('act-in-name', Q, {'mech:credential','directed-identifier'}, Q),
 'dtg-zkp-tf:delegation': (Q, Q, {'hops:multi','attenuating'}, Q),
 'dtg-zkp-tf:delegate': (Q, Q, Q, Q),
 'dtg-htx-taxonomy:delegation': ('permissions', Q, {'bounded','revocable'}, Q),
 'dtg-architecture-baseline:delegated-control': ('act-in-name', Q, {'bounded'}, Q),
 'dtg-architecture-baseline:delegate': (Q, Q, Q, Q),
 'dtg-architecture-baseline:delegation': (Q, Q, Q, Q),
 'dtg-fpp-white-paper:delegator': ('act-in-name', Q, {'mech:credential'}, Q),
 'dtg-fpp-white-paper:verifiable-delegation-credential': ('act-in-name', Q, {'mech:credential'}, Q),
 'dtg-fpp-white-paper:delegation': ('namespace', {'registry'}, {'mech:registry-hierarchy'}, Q),
 'toip-main-glossary:delegation': ('act-in-name', {P,O}, Q, Q),
 'toip-main-glossary:delegator': ('act-in-name', {P,O}, Q, Q),
 'toip-main-glossary:delegatee': ('act-in-name', {P,O}, Q, Q),
 'toip-main-glossary:delegation-credential': ('act-in-name', Q, {'mech:credential'}, Q),
 'essif-lab-framework:delegate': ('obligation', {P,O}, Q, 'delegatee'),
 'essif-lab-framework:mandate': ('act-in-name', {P,O}, {'bounded'}, 'delegator'),
 'w3c-did-1.0:did-delegate': ('key-use', Q, {'mech:did-document'}, Q),
 'keri-wot-terms:delegation': ('representative-body', {P}, Q, Q),
 'dtg-architecture-baseline:delegate': (Q, Q, Q, Q),
 'keri-acdc-spec:delegation': (Q, Q, {'mech:credential'}, Q),
 'keri-acdc-spec:delegate': ('permissions', Q, {'mech:credential','hops:multi','attenuating'}, Q),
 'keri-dossier-spec:delegation': (Q, Q, Q, Q),
 'keri-spec:delegate-delegatee': ('identifier-control', {AID}, {'mech:kel'}, 'delegator'),
}
for t in ['keri-suite-glossary:delegated-identifier','keri-suite-glossary:cooperative-delegation',
          'keri-suite-glossary:nested-cooperative-delegated-identifiers','keri-suite-glossary:delegator','keri-suite-glossary:delegatee',
          'keri-wot-terms:delegated-identifier','keri-wot-terms:cooperative-delegation','keri-wot-terms:nested-cooperative-delegated-identifiers',
          'keri-spec:delegation','keri-spec:delegator','keri-spec:delegated-identifier','keri-did-webs:delegated']:
    V[t] = ('identifier-control', {AID}, {'mech:kel'}, Q)
# a tref with no quote of its own: characteristics come from quotes only
V['keri-suite-glossary:delegation'] = (Q, Q, Q, Q)
V.update({
 # ---- TA-011 principal. Reference: VTI principal
 'dtg-vti-spec:principal': ('represented-party', {P,O,A}, {'authority-source'}, Q),
 'dtg-fpp-white-paper:principal': ('represented-party', {P,O}, {'authority-source'}, 'principal'),
 'dtg-vsc-registry:principal': ('requester-data-subject', Q, Q, Q),
 'dtg-trust-tasks-registry:role-principal-the-did-the-connection-is-authenticated-as': ('authenticated-identity', Q, Q, Q),
 'dtg-trust-tasks-registry:role-caller-any-authenticated-principal': ('authenticated-identity', Q, Q, Q),
 'dtg-trust-tasks-registry:role-principal-each-grants-delegate': ('delegate-side', Q, Q, Q),
 'dtg-trust-tasks-registry:role-requester-a-principal-or-a-member-did-or-a-principal-holding-a-session-attach-of-it': ('authenticated-identity', Q, Q, Q),
 'dtg-trust-tasks-registry:role-the-principals-vta': ('represented-party', Q, Q, Q),
 'dtg-trust-tasks-registry:role-vta-principal': ('represented-party', Q, Q, Q),
 'dtg-trust-tasks-registry:role-principal': (Q, Q, Q, Q),
 'dtg-trust-tasks-spec:principal': ('represented-party', Q, {'can-stop-task'}, Q),
 'dtg-cred-spec:principal': ('represented-party', Q, Q, Q),
 'dtg-zkp-spec:principal': ('represented-party', Q, {'chain-root'}, Q),
 'dtg-zkp-tf:principal': ('represented-party', Q, Q, Q),
 'toip-main-glossary:principal': ('represented-party', {P,O}, Q, Q),
 'essif-lab-framework:principal': ('represented-party', {P,O}, {'only-during-action'}, Q),
 'keri-suite-glossary:controller': ('identifier-control', Q, {'mech:kel'}, Q),  # under TA-011 this is the KERI false-friend check
 # ---- TA-018 controller. Reference: W3C CID controller
 'w3c-cid-1.0:controller': ('identifier-control', {'entity'}, {'mech:document','crypto-proof'}, Q),
 'dtg-cred-spec:controller': ('identifier-control', Q, Q, Q),
 'dtg-trust-tasks-spec:verifiable-identifier': ('identifier-control', Q, {'crypto-proof'}, Q),
 'dtg-trust-tasks-spec:controller': ('identifier-control', Q, {'mech:document'}, Q),
 'dtg-vti-spec:controller': ('identifier-control', Q, {'crypto-proof'}, Q),
 'dtg-zkp-spec:controller': ('identifier-control', Q, Q, Q),
 'dtg-zkp-tf:controller': ('identifier-control', Q, Q, Q),
 'dtg-fpp-white-paper:controller': ('identifier-control', Q, {'crypto-proof'}, Q),
 'dtg-architecture-baseline:controller': ('node-control', Q, Q, Q),
 'dtg-trust-tasks-registry:role-account-controller-or-administrator': ('account-control', Q, Q, Q),
 'w3c-did-1.0:did-controller': ('identifier-control', {'entity'}, {'mech:document'}, Q),
 'toip-main-glossary:controller': ('identifier-control', {'entity'}, {'crypto-proof'}, Q),
 'toip-main-glossary:did-controller': ('identifier-control', {'entity'}, {'mech:document'}, Q),
 'toip-main-glossary:toip-controller': ('identifier-control', Q, Q, Q),
 'toip-main-glossary:identity-controller': ('identity-control', {P,O}, Q, Q),
 'toip-main-glossary:device-controller': ('device-control', Q, Q, Q),
 'toip-main-glossary:control-authority': ('control-relation', Q, Q, Q),
 'essif-lab-framework:controller': ('behaviour-assurance-role', Q, Q, Q),
 'essif-lab-framework:controllership': ('behaviour-assurance-capability', Q, Q, Q),
 'essif-lab-framework:control': ('resources-and-processes', Q, Q, Q),
 'keri-acdc-spec:on-behalf-of': ('identifier-control', Q, {'crypto-proof'}, 'identifier'),
 'keri-suite-glossary:rotation-authority': ('key-rotation-right', Q, Q, Q),
 'keri-wot-terms:rotation-authority': ('key-rotation-right', Q, Q, Q),
})
KERI_CTRL = ('identifier-control', {'entity','entity-set'}, {'mech:kel','crypto-proof'}, Q)
for t in ['keri-suite-glossary:controller@TA-018','keri-wot-terms:controller','keri-spec:controller','keri-acdc-spec:controller','keri-did-webs:controller']:
    V[t] = KERI_CTRL

def compare(a, b):
    """Return (relation, differs_on, deviation, known) comparing term a with reference b."""
    (ka, ca, fa, ta), (kb, cb, fb, tb) = a, b
    differs, known, direction = [], 0, None
    if ka != Q and kb != Q:
        known += 1
        if ka != kb: differs.append('kind')
    if ca != Q and cb != Q:
        known += 1
        if ca != cb:
            if ca < cb: direction = 'Narrower'
            elif ca > cb: direction = 'Broader'
            differs.append('coverage')
    if fa != Q and fb != Q:
        known += 1
        c = contradict(fa, fb)
        if c: differs.append('conditions(' + ','.join(c) + ')')
    if ta != Q and tb != Q:
        known += 1
        if ta != tb: differs.append('attribution')
    if 'kind' in differs: rel = 'Related'
    elif ka == Q or kb == Q:
        rel = 'Differs (kind unknown)' if differs else 'Insufficient evidence'
    elif 'coverage' in differs: rel = direction or 'Related'   # broader/narrower, plus any condition differences
    elif differs: rel = 'Close match'
    else: rel = 'Exact match' if known >= 3 else 'Consistent (partial evidence)'
    return rel, differs, len(differs), known

def word_axis(term_id, words):
    w = term_id.split(':', 1)[1].lower()
    if any(w == x or w in (x, x + 's') for x in words): return 'same'
    if any(x in w for x in words): return 'variant'
    return 'different'

def cell(word, rel):
    same_meaning = rel in ('Exact match', 'Close match', 'Consistent (partial evidence)')
    if rel == 'Insufficient evidence': return '?'
    if rel == 'Differs (kind unknown)': return 'a?' if word in ('same','variant') else '?'
    if rel == 'No counterpart': return 'd'
    if word in ('same', 'variant'): return 'c' if same_meaning else 'a'
    return 'b' if same_meaning else 'e'

def agent_cell(word, m):
    lab = m['alignment'] or m['relation']
    if lab in ('One source only', 'No counterpart'): return 'd'
    same_meaning = lab in ('Aligned', 'Similar, different words', 'Exact match', 'Close match')
    if word in ('same', 'variant'): return 'c' if same_meaning else 'a'
    return 'b' if same_meaning else 'e'

M = list(csv.DictReader(open(os.path.join(BASE, 'data/mappings.csv'))))
out, chars = [], []
for m in M:
    cid = m['concept_id']
    if cid not in REF: continue
    tid = m['term_id']
    key = tid + '@TA-018' if (tid == 'keri-suite-glossary:controller' and cid == 'TA-018') else tid
    word = word_axis(tid, REF[cid]['words']) if tid.split(':', 1)[1] else 'none'
    if m['relation'] == 'No counterpart':
        rel, differs, dev, known = 'No counterpart', [], '', 0
    else:
        rel, differs, dev, known = compare(V[key], V[REF[cid]['term']])
    k, cov, cond, att = V.get(key, (Q, Q, Q, Q))
    fmt = lambda x: x if isinstance(x, str) else ';'.join(sorted(x))
    chars.append(dict(concept_id=cid, term_id=tid, kind=k, coverage=fmt(cov), conditions=fmt(cond), attribution=att))
    ours, theirs = cell(word, rel), agent_cell(word, m)
    out.append(dict(concept_id=cid, term_id=tid, word=word, relation=rel, deviation=dev, differs_on=';'.join(differs),
                    evidence=f'{known}/4', cell=ours, agent_label=m['alignment'] or m['relation'], agent_cell=theirs,
                    agree='yes' if ours == theirs else ('no evidence' if ours == '?' else 'NO')))
def w(name, rows):
    with open(os.path.join(BASE, 'pilot', name), 'w', newline='', encoding='utf-8') as f:
        dw = csv.DictWriter(f, fieldnames=list(rows[0])); dw.writeheader(); dw.writerows(rows)
w('characteristics.csv', chars); w('mappings-two-axis.csv', out)

# summary
from collections import Counter
print('rows', len(out))
for cid in REF:
    rows = [r for r in out if r['concept_id'] == cid]
    print(cid, 'cells', dict(Counter(r['cell'] for r in rows)), 'agree', dict(Counter(r['agree'] for r in rows)))
print('\nDISAGREEMENTS')
for r in out:
    if r['agree'] == 'NO':
        print(f"{r['concept_id']} {r['term_id']}: ours {r['cell']}/{r['relation']} ({r['differs_on']}) vs agent {r['agent_cell']}/{r['agent_label']}")
print('\nPAIRWISE examples (no reference involved)')
for a, b in [('dtg-vti-spec:delegate', 'dtg-cred-spec:verifiable-delegation-credential'),
             ('dtg-vti-spec:delegate', 'keri-spec:delegated-identifier'),
             ('dtg-zkp-tf:delegation', 'dtg-cred-spec:delegation'),
             ('keri-acdc-spec:delegate', 'dtg-vti-spec:delegate'),
             ('dtg-fpp-white-paper:principal', 'toip-main-glossary:principal'),
             ('keri-spec:controller', 'w3c-did-1.0:did-controller')]:
    print(a, 'vs', b, '->', compare(V[a], V[b])[:3])
