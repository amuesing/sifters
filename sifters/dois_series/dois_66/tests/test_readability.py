"""Refactoring must preserve the music, settings, and independent velocity checks."""
import subprocess
import sys
import tempfile
import unittest

from test_engine import project_copy, run, set_notes, snapshot


class ReadabilityContracts(unittest.TestCase):
    def test_rhythm_and_pitch_unchanged_from_dois_25(self):
        baseline = snapshot('dois_25_notes.json')
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stderr)
            # Velocity is deliberately NOT compared: dois_30 derives the weather from
            # the sieve, which moves 210 of the 328 velocities. No NOTE may move.
            def structure(tracks):
                return [[[n[0], n[1], n[2], n[4]] for n in tr] for tr in tracks]
            self.assertEqual({k: structure(v) for k, v in set_notes(root).items()},
                             {k: structure(v) for k, v in baseline.items()})

    def test_settings_stay_unchanged_and_velocity_errors_are_detected(self):
        # Exercise the complete composition pipeline and its independent checker.
        script = '''
import contextlib
import copy
import io
from pathlib import Path
import config
import compose
import check
import mido

before = copy.deepcopy(config.INSTRUMENT_CONFIGS)
captured = []
original_verify = compose.verify

def capture(*args):
    captured.append(args)
    return original_verify(*args)

compose.verify = capture
with contextlib.redirect_stdout(io.StringIO()):
    compose.main()
assert config.INSTRUMENT_CONFIGS == before, "render mutated composition settings"
voices, periods, _, note_layers, _, prefix, _, *_rest = captured[0]
timeline = check.expected_timeline(prefix)
assert all(v.accents and v.step_ticks > 0 for v in voices)

# A wrong early note must not be hidden by later notes in the same accent state.
path = Path(config.OUTPUT_DIRS['mid']) / f"{prefix}.mid"
original = path.read_bytes()
mid = mido.MidiFile(path)
d = next(t for t in mid.tracks if any(m.type == 'track_name' and m.name == 'B' for m in t))
first = next(m for m in d if m.type == 'note_on' and m.velocity)
first.velocity = 2
mid.save(path)
failures = []
check.check_every_velocity(lambda ok, message: failures.append(message) if not ok else None,
                           voices, prefix, timeline, note_layers)
assert failures and '1 note(s)' in failures[0], failures
path.write_bytes(original)

# Agreement between all voices is insufficient when they share a wrong table.
mid = mido.MidiFile(path)
for track in mid.tracks:
    for message in track:
        if message.type == 'note_on' and message.velocity:
            message.velocity = 64
mid.save(path)
failures = []
check.check_every_velocity(lambda ok, message: failures.append(message) if not ok else None,
                           voices, prefix, timeline, note_layers)
assert failures and '2214 note(s)' in failures[0], failures     # A's and B's 1080, C's and D's 27
'''
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            result = subprocess.run([sys.executable, '-B', '-c', script], cwd=root,
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
