import json, pathlib

M = json.loads((pathlib.Path(__file__).parents[1] / 'corpus' / 'manifest.json').read_text())

def test_counts():
    pos = [p for p in M['patterns'] if p['kind'] == 'positive']
    neg = [p for p in M['patterns'] if p['kind'] == 'negative']
    assert len(pos) == 50 and len(neg) == 20

def test_ids_unique():
    ids = [p['id'] for p in M['patterns']]
    assert len(ids) == len(set(ids))

def test_every_pattern_has_an_expected_finding():
    assert all(p['expected_finding'] for p in M['patterns'])
