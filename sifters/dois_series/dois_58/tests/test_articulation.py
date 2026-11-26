"""How long a note sounds: one step by default, or held until the voice's next attack.

ARTICULATION = 'held' (dois_43) makes the sieve's gaps into durations, for a sustained
patch whose envelopes and wavetable position need time to move. Since dois_55 a note is
held no further than the end of its pass: a pass is a clip in the Live Set, and a clip
cannot hold a note into the next.
"""
import sys
import tempfile
import unittest

from test_engine import PROJECT, project_copy, run, voice_track

UNITS = {'A': 120, 'D': 75}


class HeldNotes(unittest.TestCase):
    """ARTICULATION = 'held': the sieve's gaps become durations."""

    def test_every_note_lasts_until_its_voice_s_next_attack(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            config = root / 'config.py'
            text = config.read_text()
            self.assertIn("ARTICULATION = 'step'", text)
            config.write_text(text.replace("ARTICULATION = 'step'", "ARTICULATION = 'held'"))
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout[-2000:] + result.stderr)
            self.assertNotIn('FAILED', result.stdout)
            for voice, unit in UNITS.items():
                track = voice_track(root / 'mid' / 'dois_58.mid', voice)
                onsets = [o for o, *_ in track]
                ends = onsets[1:] + [24000]
                span = 40 * unit                       # a pass: the sieve's 40 steps
                for (onset, length, *_), end in zip(track, ends):
                    self.assertEqual(onset + length, min(end, (onset // span + 1) * span),
                                     (voice, onset))
            # Inside a pass A's gaps are 1 and 2 steps (B's, in dois_43-57, 2 to 6); a
            # pass's last note is held only to the pass's end, so it is judged by the rule
            # above, not by this set.
            a = voice_track(root / 'mid' / 'dois_58.mid', 'A')
            inside = [length for (onset, length, *_), (after, *_) in zip(a, a[1:])
                      if onset // 4800 == after // 4800]
            self.assertEqual({length // 120 for length in inside}, {1, 2})

    def test_the_default_is_still_one_step(self):
        sys.path.insert(0, str(PROJECT))
        try:
            import config
            self.assertEqual(config.ARTICULATION, 'step')
            self.assertEqual(config.GATE_RATIO, 1.0)
        finally:
            sys.path.remove(str(PROJECT))


if __name__ == '__main__':
    unittest.main()
