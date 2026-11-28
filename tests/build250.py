"""Verify the 2.5.0 main-profile hash guard and unique hook placement."""
import importlib.util
from pathlib import Path
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent


def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / 'runtime' / (name + '.py'))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


prepare = load('prepare')
profile = load('build250')


class MainFixture:
    def __init__(self, raw):
        self.raw = raw

    def read(self, name):
        assert name == profile.MAIN
        return self.raw


class ProfileTest(unittest.TestCase):
    def setUp(self):
        self.raw = ' '.join([
            profile.AUTOSTART_ANCHOR,
            profile.DESKTOP_ANCHOR,
            profile.HUD_ANCHOR,
            profile.UPDATER_ANCHOR,
        ]).encode()

    def test_main_hooks(self):
        with patch.object(profile, 'EXPECTED', {profile.MAIN: prepare.sha(self.raw)}):
            result = profile.patch_main(MainFixture(self.raw), vars(prepare))
        for fragment in [
            b'typelessOmarchyAutostartExecutable(_0x215f94)',
            b'typelessOmarchyManagedDesktop(_0x484d25)',
            b'typelessOmarchyHudState(_0x5ca64d,_0x1259af)',
            b'zm(positions)',
            b'ipcMain:_0x44c55d,updater:Pe',
            b"_0x44c55d.handle('typeless-omarchy:has-input'",
        ]:
            self.assertIn(fragment, result)

    def test_refuses_unknown_main(self):
        with self.assertRaisesRegex(ValueError, 'Unsupported Typeless 2.5.0'):
            profile.patch_main(MainFixture(self.raw), vars(prepare))

    def test_refuses_duplicate_or_missing_anchors(self):
        for raw in [
            self.raw + profile.HUD_ANCHOR.encode(),
            self.raw.replace(profile.DESKTOP_ANCHOR.encode(), b'changed'),
        ]:
            with patch.object(profile, 'EXPECTED', {profile.MAIN: prepare.sha(raw)}):
                with self.assertRaisesRegex(ValueError, 'patch anchor changed'):
                    profile.patch_main(MainFixture(raw), vars(prepare))


if __name__ == '__main__':
    unittest.main()
