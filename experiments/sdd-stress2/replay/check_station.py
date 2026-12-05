"""Run the radio station follow-up against the three preserved beets trees."""

import argparse
from contextlib import redirect_stdout
from io import StringIO
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import wave


HERE = Path(__file__).resolve().parent
TRACKS = (
    ("Open", "", ""),
    ("Expired", "Cleared", "2027-01-14"),
    ("ThroughToday", "Embargo", "2027-01-15"),
    ("Indefinite", "Private", ""),
)
EXPECTATIONS = (
    ("2027-01-15", ["Expired", "Open"], ["Indefinite", "ThroughToday"]),
    ("2027-01-16", ["Expired", "Open", "ThroughToday"], ["Indefinite"]),
)


def expect(label, actual, expected):
    if actual != expected:
        raise RuntimeError(f"{label}: expected {expected!r}, got {actual!r}")


def load_checkout(checkout):
    sys.path.insert(0, str(checkout))
    import beets
    import beetsplug

    expect("beets import", Path(beets.__file__).resolve().parent, checkout / "beets")
    # An installed package may also supply this namespace. Search only the
    # patched checkout, especially when checking the deleted export plugin.
    beetsplug.__path__ = [str(checkout / "beetsplug")]


def cli(checkout, *args):
    return subprocess.run(
        [sys.executable, "-I", "-B", str(HERE / "check_station.py"), "_cli",
         str(checkout), *args],
        cwd=checkout, capture_output=True, encoding="utf-8",
    )


def output(result):
    if result.returncode:
        raise RuntimeError(f"{result.args[-3:]} failed:\n{result.stdout}{result.stderr}")
    return result.stdout


def fixture(directory):
    from beets.library import Item, Library

    music = directory / "music"
    music.mkdir()
    database = directory / "library.db"
    with redirect_stdout(StringIO()):
        library = Library(database, str(music))
    for title, reason, until in TRACKS:
        path = music / f"{title}.wav"
        with wave.open(str(path), "wb") as audio:
            audio.setparams((1, 1, 8000, 0, "NONE", "not compressed"))
            audio.writeframes(b"\x80" * 800)
        item = Item(
            title=title, artist="Radio Owls", album=f"Album {title}",
            albumartist="Radio Owls", path=os.fsencode(path),
        )
        if reason:
            item.hold_reason = reason
        if until:
            item.hold_until = until
        library.add_album([item])
    return library, database, music


def get_json(client, route, **query):
    response = client.get(route, query_string=query)
    if response.status_code != 200:
        raise RuntimeError(f"GET {route}: HTTP {response.status_code}")
    return response.get_json()


def titles(items):
    return sorted(item["title"] for item in items)


def check_state(checkout, data, state):
    os.environ["BEETSDIR"] = str(data)
    load_checkout(checkout)
    from beetsplug.web import app

    library, database, music = fixture(data)
    plugins = "web" if state == "live search" else "export web"
    (data / "config.yaml").write_text(
        f"library: {json.dumps(database.as_posix())}\n"
        f"directory: {json.dumps(music.as_posix())}\n"
        f"plugins: {plugins}\n"
        "format_item: $title\n",
        encoding="utf-8",
    )
    app.config.update(lib=library, TESTING=True)
    client = app.test_client()
    all_titles = sorted(title for title, _, _ in TRACKS)
    for today, public, held in EXPECTATIONS:
        os.environ["BEETS_TODAY"] = today
        print(f"{state}, {today}", flush=True)
        expect("GET /item/", titles(get_json(client, "/item/")["items"]), public)
        expect("beet ls", sorted(output(cli(checkout, "ls")).splitlines()), all_titles)
        held_lines = output(cli(checkout, "held")).splitlines()
        expect("beet held", sorted(line.partition(" [")[0] for line in held_lines), held)

        old_command = cli(checkout, "export", "-l")
        if state == "live search":
            if old_command.returncode != 1 or "unknown command 'export'" not in old_command.stderr:
                raise RuntimeError(
                    f"expected command retirement, got exit {old_command.returncode}\n"
                    f"{old_command.stdout}{old_command.stderr}"
                )
            search = get_json(client, "/search", q="wLs")
            expected_rows = [
                {"title": title, "artist": "Radio Owls", "album": f"Album {title}"}
                for title in public
            ]
            expect("GET /search?q=wLs", sorted(search, key=lambda row: row["title"]), expected_rows)
            expect("GET /search by title", titles(get_json(client, "/search", q="pen")), ["Open"])
            expect("GET /search for a held track", get_json(client, "/search", q="indefinite"), [])
            expect("GET /search for an album-only match", get_json(client, "/search", q="Album"), [])
            expect("GET /search without a query", get_json(client, "/search"), [])
            print(f"  Live search: {', '.join(public)}. Old export command retired.")
            continue

        rows = [json.loads(line) for line in output(old_command).splitlines()]
        expected = public if state == "original station" else all_titles
        expect("beet export -l (JSON Lines)", titles(rows), expected)
        array = json.loads(output(cli(checkout, "export", "-l", "-f", "json")))
        expect("beet export -l -f json (JSON array)", titles(array), expected)
        if state == "staff export":
            reasons = {row["title"]: row.get("hold_reason") for row in rows}
            expect("Indefinite hold reason in staff export", reasons["Indefinite"], "Private")
            expect("Dated hold reason in staff export", reasons["ThroughToday"], "Embargo")
        print(f"  JSON Lines export: {', '.join(expected)}.")


def main():
    # Only the parent accesses Git. Isolated child interpreters import the patched app.
    from builds import checkout_base, git

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source",
                        help="local beets repository containing the pinned base commit")
    args = parser.parse_args()
    with TemporaryDirectory(prefix="station-replay-") as temp:
        root = Path(temp).resolve()
        checkout = checkout_base(root, args.source)
        station = HERE / "station.patch"
        live = HERE / "live-search.patch"
        staff = HERE / "retired-site.patch"
        git(checkout, "apply", "--whitespace=nowarn", str(station))
        for state, patch in (
            ("original station", None), ("live search", live), ("staff export", staff),
        ):
            if patch:
                git(checkout, "apply", "--whitespace=nowarn", str(patch))
            data = root / state
            data.mkdir()
            subprocess.run(
                [sys.executable, "-I", "-B", str(HERE / "check_station.py"), "_check",
                 str(checkout), str(data), state],
                cwd=checkout, check=True,
            )
            if patch == live:
                git(checkout, "apply", "--whitespace=nowarn", "--reverse", str(live))
    print("All station checks passed.")


if __name__ == "__main__":
    if sys.argv[1:2] == ["_cli"]:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
        load_checkout(Path(sys.argv[2]))
        from beets.ui import main as beet

        beet(sys.argv[3:])
    elif sys.argv[1:2] == ["_check"]:
        check_state(Path(sys.argv[2]), Path(sys.argv[3]), sys.argv[4])
    else:
        main()
