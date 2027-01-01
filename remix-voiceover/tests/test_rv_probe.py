from __future__ import annotations

import json
import os
import subprocess
import sys
import uuid
from pathlib import Path

from make_fixtures import make_all

ROOT = Path(__file__).resolve().parents[1]
RV = ROOT / "scripts" / "rv.py"


def _workdir(name: str) -> Path:
    if "RV_TEST_TMPDIR" not in os.environ:
        raise AssertionError('RV_TEST_TMPDIR must name a directory under the system temp (cleanup tests need it), e.g. RV_TEST_TMPDIR="$(mktemp -d)" python -m pytest remix-voiceover/tests')
    base = Path(os.environ["RV_TEST_TMPDIR"]).resolve()
    base.mkdir(parents=True, exist_ok=True)
    target = base / f"rv-{name}-{uuid.uuid4().hex}"
    target.mkdir()
    return target


def test_probe_video_and_audio_only() -> None:
    workdir = _workdir("probe")
    fixtures = make_all(workdir)
    for key, expected_kind in (("speech_drop_video", "video"), ("audio_only", "audio-only")):
        out = workdir / f"{key}_probe.json"
        subprocess.run([sys.executable, str(RV), "probe", str(fixtures[key]), "--json-out", str(out)], check=True)
        data = json.loads(out.read_text(encoding="utf-8"))
        assert data["container_kind"] == expected_kind
        assert data["source_sha256"]
        assert len(data["audio_streams"]) >= 2
        assert data["supported_shape"]["supported"] is True

    single = workdir / "single_probe.json"
    subprocess.run([sys.executable, str(RV), "probe", str(fixtures["single_lane"]), "--json-out", str(single)], check=True)
    single_data = json.loads(single.read_text(encoding="utf-8"))
    assert len(single_data["audio_streams"]) == 1
    assert single_data["supported_shape"]["supported"] is True
    assert single_data["supported_shape"]["mode"] == "single-program-repair"


def test_later_subcommands_are_registered_with_required_args() -> None:
    proc = subprocess.run([sys.executable, str(RV), "verify"], text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    assert proc.returncode == 2
    assert "--manifest" in proc.stderr
    assert "--plan" in proc.stderr


def test_ffmpeg_release_parsing() -> None:
    sys.path.insert(0, str(ROOT / "scripts"))
    from rv.ffio import ffmpeg_release

    assert ffmpeg_release("ffmpeg version 6.1.1-3ubuntu5 Copyright (c) 2000-2023") == (6, 1)
    assert ffmpeg_release("ffmpeg version 5.1.6-0+deb12u1 Copyright") == (5, 1)
    assert ffmpeg_release("ffmpeg version n7.0.2 Copyright") == (7, 0)
    assert ffmpeg_release("ffmpeg version 7.1-static https://johnvansickle.com") == (7, 1)
    assert ffmpeg_release("ffmpeg version N-118000-gabcdef Copyright") is None


def test_probe_refuses_ffmpeg_older_than_7() -> None:
    workdir = _workdir("old-ffmpeg")
    bindir = workdir / "bin"
    bindir.mkdir()
    fake = bindir / "ffmpeg"
    fake.write_text(
        "#!/bin/sh\necho 'ffmpeg version 6.1.1-3ubuntu5 Copyright (c) 2000-2023 the FFmpeg developers'\n",
        encoding="utf-8",
    )
    fake.chmod(0o755)
    media = workdir / "input.wav"
    media.write_bytes(b"not inspected: the version check runs first")
    out = workdir / "probe.json"
    env = dict(os.environ, PATH=f"{bindir}{os.pathsep}{os.environ.get('PATH', '')}")
    proc = subprocess.run(
        [sys.executable, str(RV), "probe", str(media), "--json-out", str(out)],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        env=env,
    )
    assert proc.returncode != 0
    assert "FFmpeg 7.0 or newer is required (found 6.1" in proc.stderr
    assert not out.exists()
