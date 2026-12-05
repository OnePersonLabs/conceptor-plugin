"""Test harness for the hidden suite.

Everything goes through the real command line: `python -m beets ...` in a subprocess, with BEETSDIR
pointing at a throwaway directory.  Audio fixtures are silent WAV files generated here (any length),
tagged with mediafile.  Nothing is imported from the implementation under test.
"""
import json
import os
import subprocess
import sys
import wave
from pathlib import Path

import yaml

SESSION = int(os.environ.get("CSDD2_SESSION", "15"))
IMPL = os.environ.get("CSDD2_IMPL", ".")
AUDIO_EXT = {".wav", ".mp3", ".flac", ".ogg", ".m4a"}
RECORDER = str(Path(__file__).parent / "rsrc" / "recorder.py")


def make_wav(path, seconds):
    """A silent mono 16-bit WAV of exactly `seconds` (float, 0.01 s resolution)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    rate = 100
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)   # 16-bit keeps the data chunk even-sized, which the tag reader needs
        w.setframerate(rate)
        w.writeframes(bytes(2) * int(round(seconds * rate)))


def tag(path, **fields):
    import mediafile
    mf = mediafile.MediaFile(str(path))
    for k, v in fields.items():
        setattr(mf, k, v)
    mf.save()


def read_tag(path, field):
    import mediafile
    return getattr(mediafile.MediaFile(str(path)), field)


class World:
    def __init__(self, tmp_path):
        self.tmp = Path(tmp_path)
        self.home = self.tmp / "beetsdir"
        self.lib = self.tmp / "library"
        self.attic = self.tmp / "attic"
        self.incoming = self.tmp / "incoming"
        self.pldir = self.tmp / "playlists"
        self.played = self.tmp / "played.json"
        for p in (self.home, self.lib, self.incoming, self.pldir):
            p.mkdir(parents=True, exist_ok=True)
        self.today = None
        self.n = 0
        self.cfg = {
            "directory": str(self.lib),
            "library": str(self.home / "library.db"),
            "attic": str(self.attic),
            "plugins": ["duplicates", "random", "play", "smartplaylist", "export", "info"],
            "ui": {"color": False},
            "threaded": False,
            "create_backup_before_migrations": False,
            "import": {"copy": True, "write": False, "log": str(self.tmp / "import.log")},
            "play": {"command": f'"{sys.executable}" "{RECORDER}" "{self.played}"', "warning_threshold": 0},
            "smartplaylist": {"playlist_dir": str(self.pldir), "auto": True, "playlists": []},
        }
        self.write_config()

    # -- configuration -----------------------------------------------------
    def write_config(self):
        (self.home / "config.yaml").write_text(yaml.safe_dump(self.cfg), encoding="utf-8")

    def set(self, section, value=None, **kw):
        """set("import", duplicate_action="keep") or set("format_raw_length", True)."""
        if kw:
            self.cfg.setdefault(section, {}).update(kw)
        else:
            self.cfg[section] = value
        self.write_config()

    def playlist(self, name, query, **kw):
        self.cfg["smartplaylist"]["playlists"].append({"name": name, "query": query})
        self.cfg["smartplaylist"].update(kw)
        self.write_config()

    # -- raw access --------------------------------------------------------
    def beet(self, *args, stdin="", today=None):
        env = dict(os.environ)
        env["PYTHONPATH"] = IMPL
        env["BEETSDIR"] = str(self.home)
        env["PYTHONIOENCODING"] = "utf-8"
        env["PYTHONDONTWRITEBYTECODE"] = "1"
        env.pop("BEETS_TODAY", None)
        if today or self.today:
            env["BEETS_TODAY"] = today or self.today
        p = subprocess.run([sys.executable, "-m", "beets", *map(str, args)], input=stdin,
                           capture_output=True, text=True, encoding="utf-8", errors="replace",
                           env=env, cwd=str(self.tmp), timeout=120)
        return p.returncode, p.stdout, p.stderr

    def ok(self, *args, **kw):
        rc, out, err = self.beet(*args, **kw)
        assert rc == 0, f"beet {' '.join(map(str, args))} -> rc={rc}\n{out[-600:]}\n{err[-900:]}"
        return out

    def fail(self, *args, **kw):
        rc, out, err = self.beet(*args, **kw)
        assert rc != 0, f"beet {' '.join(map(str, args))} should have failed; printed:\n{out[-600:]}"
        return out + err

    def lines(self, *args, **kw):
        return [l for l in self.ok(*args, **kw).splitlines() if l.strip()]

    # -- fixtures ----------------------------------------------------------
    def album(self, artist, album, tracks, catalognum=None, folder=None):
        """Create a folder of tagged WAVs in incoming/.  tracks: [(title, seconds), ...]."""
        self.n += 1
        d = self.incoming / (folder or f"drop{self.n:02d}")
        for i, (title, seconds) in enumerate(tracks, 1):
            f = d / f"{i:02d} {title}.wav"
            make_wav(f, seconds)
            fields = dict(artist=artist, albumartist=artist, album=album, title=title, track=i)
            if catalognum:
                fields["catalognum"] = catalognum
            tag(f, **fields)
        return d

    def add(self, artist, album, tracks, catalognum=None, flags=()):
        """Create an album and import it quietly, as-is."""
        d = self.album(artist, album, tracks, catalognum)
        self.imp(d, *flags)
        return d

    def imp(self, path, *flags):
        return self.ok("import", "-q", "-A", *flags, str(path))

    # -- observations ------------------------------------------------------
    def titles(self, *query):
        return self.lines("ls", "-f", "$title", *query)

    def albums(self, *query):
        return self.lines("ls", "-a", "-f", "$album", *query)

    def path_of(self, title):
        out = self.lines("ls", "-f", "$path", f"title:{title}")
        assert len(out) == 1, out
        return Path(out[0])

    def field(self, title, name):
        out = self.lines("ls", "-f", "$" + name, f"title:{title}")
        assert len(out) == 1, out
        return out[0]

    @staticmethod
    def audio(root):
        root = Path(root)
        if not root.exists():
            return []
        return sorted(p.relative_to(root).as_posix() for p in root.rglob("*")
                      if p.is_file() and p.suffix.lower() in AUDIO_EXT)

    def lib_audio(self):
        return self.audio(self.lib)

    def attic_audio(self):
        return self.audio(self.attic)

    def played_raw(self):
        if not self.played.exists():
            return []
        return [Path(p) for p in json.loads(self.played.read_text(encoding="utf-8"))]

    def played_paths(self):
        if not self.played.exists():
            return []
        return [Path(p).name for p in json.loads(self.played.read_text(encoding="utf-8"))]

    def m3u(self, name):
        f = self.pldir / name
        if not f.exists():
            return None
        return f.read_text(encoding="utf-8", errors="replace").splitlines()

    def m3u_tracks(self, name):
        lines = self.m3u(name)
        if lines is None:
            return None
        return [Path(l.strip().replace("\\", "/")).name for l in lines if l.strip() and not l.startswith("#")]
