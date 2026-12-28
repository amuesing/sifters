"""The arrangements (dois_66): the orders A and B walk the table in, each the whole piece.

All four are derived, differing only in which residues turn and which way: 'backward' (dois_60
to 63's order), 'forward', 'sieve' (both moduli at every statement, so A's slow and fast
statements follow the sieve's own rhythm) and 'mixed'. Each is its own MIDI file and its own
block of scenes in the one Live Set, the first the piece's own.
"""
import gzip
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET

import mido

from test_engine import PROJECT, project_copy, psappha_plans, run, without_shadows

sys.path.insert(0, str(PROJECT))

SIEVE = 'SSfSSfSfSfSSSSSfSSfSSfSSfSfSSSfSfSfSSSSf'      # psappha's 40 steps, S a stroke
ORDERS = {      # (A's slow and fast statements, B's, the times both begin one together)
    'dois_68': ('SfSfSffSfSfSSSSfSSSfSSSSSSSSSSSffffSfSSS',
                'SfffSSSSffSSSSffSSSSSSfSffSSSSfSSSSfSSfS', 14),
    'dois_68 forward': ('SSfSfSSSSfSffffSSSSSSSSSSffSSSfSSSSfSfSf',
                        'SSSSSfffSSfSSfSSfSfSSSSfSSfSSSSSfffSSSSf', 18),
    'dois_68 sieve': (SIEVE, 'SfSSSSfSfSfSSSfSfSSfSSfSSfSSSSSfSfSfSSfS', 23),
    'dois_68 mixed': ('SSfSfSSSSfSffffSSSSSSSSSSffSSSfSSSSfSfSf',
                      'SfffSSSSffSSSSffSSSSSSfSffSSSSfSSSSfSSfS', 10),
}


def statements(path, voice):
    """A voice's slow (S, 40 sixteenths; 38 or 39 where a seam is graded) and fast (f, 25;
    26 or 27) statements, read from its track's meter changes: a statement a bar."""
    mid = mido.MidiFile(path)
    track = next(t for t in mid.tracks if any(m.type == 'track_name' and m.name == voice for m in t))
    at, changes, end = 0, [], 0
    for message in track:
        at += message.time
        if message.type == 'time_signature':
            changes.append((at, message.numerator))
        end = at
    found = ''
    for i, (start, numerator) in enumerate(changes):
        stop = changes[i + 1][0] if i + 1 < len(changes) else end
        found += ('S' if numerator > 32 else 'f') * ((stop - start) // (numerator * 120))
    return found


def meetings(a, b):
    def starts(order):
        at, found = 0, set()
        for kind in order:
            found.add(at)
            at += 40 if kind == 'S' else 25
        return found
    return len(starts(a) & starts(b)) - 1          # the opening is not a meeting


class TheArrangements(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.root = project_copy(cls.tmp.name)
        cls.result = run(cls.root)
        assert cls.result.returncode == 0, cls.result.stdout[-2000:] + cls.result.stderr
        with gzip.open(cls.root / 'live' / 'dois_68.als') as handle:
            cls.live = ET.parse(handle).getroot().find('LiveSet')

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_each_arrangement_is_a_file_of_its_own_and_verified(self):
        self.assertEqual(sorted(p.name for p in (self.root / 'mid').glob('*.mid')),
                         sorted(f'{name}.mid' for name in ORDERS))
        self.assertEqual(self.result.stdout.count('All checks passed.'), 4)
        self.assertIn("The arrangement 'backward' (the piece's own): dois_68", self.result.stdout)

    def test_each_walks_the_table_in_its_own_order(self):
        for name, (a, b, met) in ORDERS.items():
            path = self.root / 'mid' / f'{name}.mid'
            self.assertEqual((statements(path, 'A'), statements(path, 'B')), (a, b), name)
            self.assertEqual(meetings(a, b), met, name)
            self.assertEqual((a.count('S'), b.count('S')), (27, 27), name)   # the same cells

    def test_in_the_sieve_order_the_form_is_the_sieve_heard_whole(self):
        """A enters the sieve at its steps in order, so its slow and fast statements are the
        sieve's own strokes and rests; B reads them backwards, from the first."""
        a, b, _ = ORDERS['dois_68 sieve']
        self.assertEqual(a, SIEVE)
        self.assertEqual(b, SIEVE[0] + SIEVE[:0:-1])

    def test_the_first_is_the_order_the_piece_had(self):
        """'backward' is dois_60 to 63's order: the checker's reckoning of it is the plan the
        earlier tests pin (psappha_plans)."""
        script = ("import check; t = check.expected_timeline('dois_68'); "
                  "print({n: [(s, u) for _, u, s in t[n]['rows']] for n in 'AB'})")
        result = subprocess.run([sys.executable, '-B', '-c', script], cwd=self.root,
                                capture_output=True, text=True, check=True)
        self.assertEqual(result.stdout.strip(),
                         str({n: [(s, u) for s, u in plan] for n, plan in psappha_plans().items()}))

    def test_a_block_of_scenes_each_named_for_its_arrangement(self):
        scenes = self.live.find('Scenes')
        self.assertEqual(len(scenes), 160)
        self.assertEqual({i + 1: scenes[i].find('Name').get('Value') for i in (0, 40, 80, 120)},
                         {1: 'backward', 41: 'forward', 81: 'sieve', 121: 'mixed'})
        self.assertIn('scene 1, backward; scene 41, forward; scene 81, sieve; scene 121, mixed',
                      self.result.stdout)
        track = next(t for t in self.live.find('Tracks')
                     if t.find('Name/EffectiveName').get('Value') == 'C')
        slots = track.findall('DeviceChain/MainSequencer/ClipSlotList/ClipSlot')
        filled = [i + 1 for i, slot in enumerate(slots)
                  if slot.find('ClipSlot/Value/MidiClip') is not None]
        self.assertEqual(filled, [start + i for start in (1, 41, 81, 121) for i in range(8)])
        for start in (0, 40, 80, 120):          # each block plays out and stops on its own
            last = slots[start + 7].find('ClipSlot/Value/MidiClip')
            self.assertEqual(last.find('FollowAction/FollowActionEnabled').get('Value'), 'false')

    def test_the_checker_catches_a_file_holding_another_arrangement(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            script = (
                "import contextlib, io, shutil, compose, check\n"
                "captured = []\n"
                "original = compose.verify\n"
                "compose.verify = lambda *a: captured.append(a) or original(*a)\n"
                "with contextlib.redirect_stdout(io.StringIO()):\n"
                "    compose.main()\n"
                "shutil.copyfile('mid/dois_68 forward.mid', 'mid/dois_68 sieve.mid')\n"
                "print(captured[2][5], check.verify(*captured[2]))\n")
            result = subprocess.run([sys.executable, '-B', '-c', script], cwd=root,
                                    capture_output=True, text=True)
            self.assertIn('dois_68 sieve False', result.stdout, result.stderr[-1500:])


class OneArrangement(unittest.TestCase):

    def test_one_named_alone_is_the_piece_and_one_block(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            text = (root / 'config.py').read_text()
            text = text.replace("ARRANGEMENTS = ('backward', 'forward', 'sieve', 'mixed')",
                                "ARRANGEMENTS = ('sieve',)")
            (root / 'config.py').write_text(text)
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout[-2000:] + result.stderr)
            self.assertEqual([p.name for p in (root / 'mid').glob('*.mid')], ['dois_68.mid'])
            self.assertEqual(statements(root / 'mid' / 'dois_68.mid', 'A'), SIEVE)
            self.assertNotIn('The arrangement', result.stdout)
            with gzip.open(root / 'live' / 'dois_68.als') as handle:
                scenes = ET.parse(handle).getroot().find('LiveSet/Scenes')
            self.assertEqual(len(scenes), 40)
            self.assertEqual(scenes[0].find('Name').get('Value'), '')

    def test_an_unknown_arrangement_is_refused_before_writing(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            text = (root / 'config.py').read_text()
            (root / 'config.py').write_text(text.replace("'sieve', 'mixed')", "'sieve', 'sideways')"))
            result = run(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("name one or more of 'backward', 'forward', 'mixed', 'sieve'", result.stderr)
            self.assertEqual(list((root / 'mid').glob('*.mid')), [])

    def test_without_the_table_there_is_one_order(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = without_shadows(project_copy(tmp))
            text = (root / 'config.py').read_text()
            (root / 'config.py').write_text(text.replace("FORM = 'table'", 'FORM = None'))
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout[-2000:] + result.stderr)
            self.assertIn('the other arrangements (forward, sieve, mixed) are not rendered',
                          result.stdout)
            self.assertEqual([p.name for p in (root / 'mid').glob('*.mid')], ['dois_68.mid'])


if __name__ == '__main__':
    unittest.main()
