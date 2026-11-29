#!/usr/bin/env python3
"""Render a narrated HTML animation to MP4 using local Windows tools.

Project JSON schema:
{
  "html": "animation.html",
  "output": "explainer.mp4",
  "width": 1280,
  "height": 720,
  "fps": 30,
  "voice": "Microsoft Huihui Desktop",
  "rate": 0,
  "scenes": [
    {"narration": "First scene narration.", "hold_seconds": 0.7},
    {"narration": "Second scene narration."}
  ]
}

The HTML page must define window.renderAt(sceneIndex, sceneTime, globalTime).
All times are in seconds. Scene timing follows synthesized speech duration,
plus the optional hold_seconds pause after each scene.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile
import wave
from pathlib import Path


DEFAULT_HOLD_SECONDS = 0.7


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Render a narrated HTML animation to MP4 using Playwright, "
            "Windows System.Speech, and FFmpeg."
        ),
        epilog=(
            "Create a JSON project with html, output, and a scenes array. "
            "Each scene has narration and optional hold_seconds. The HTML "
            "must define window.renderAt(sceneIndex, sceneTime, globalTime)."
        ),
    )
    parser.add_argument("project", nargs="?", help="Path to the project JSON file")
    parser.add_argument(
        "--list-voices", action="store_true", help="List installed local Windows voices"
    )
    return parser.parse_args()


def require_tools() -> tuple[str, str]:
    if os.name != "nt":
        raise RuntimeError("This renderer's built-in narration currently requires Windows.")
    ffmpeg = shutil.which("ffmpeg")
    ffprobe = shutil.which("ffprobe")
    if not ffmpeg or not ffprobe:
        raise RuntimeError("FFmpeg and ffprobe must both be installed and available on PATH.")
    try:
        import playwright  # noqa: F401
    except ImportError as error:
        raise RuntimeError("Install the local Python package with: python -m pip install playwright") from error
    return ffmpeg, ffprobe


def powershell(script: str) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(
        ["powershell.exe", "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass", "-Command", script],
        text=True,
        encoding="utf-8",
        errors="replace",
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if result.returncode != 0:
        detail = result.stderr.strip() or result.stdout.strip() or "PowerShell failed."
        raise RuntimeError(detail)
    return result


def list_voices() -> None:
    result = powershell(
        "Add-Type -AssemblyName System.Speech; "
        "$s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
        "$s.GetInstalledVoices() | ForEach-Object { $_.VoiceInfo.Name + ' (' + $_.VoiceInfo.Culture.Name + ')' }; "
        "$s.Dispose()"
    )
    print(result.stdout.strip() or "No local voices found.")


def load_project(path: Path) -> tuple[dict, Path]:
    try:
        project = json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError) as error:
        raise RuntimeError(f"Cannot read project JSON: {error}") from error
    if not isinstance(project, dict):
        raise RuntimeError("Project JSON must contain an object.")
    base = path.resolve().parent

    def project_path(key: str) -> Path:
        value = project.get(key)
        if not isinstance(value, str) or not value.strip():
            raise RuntimeError(f"Project must include a non-empty '{key}' path.")
        candidate = Path(value)
        return (base / candidate).resolve() if not candidate.is_absolute() else candidate.resolve()

    html_path = project_path("html")
    output_path = project_path("output")
    if not html_path.is_file():
        raise RuntimeError(f"Animation HTML does not exist: {html_path}")
    scenes = project.get("scenes")
    if not isinstance(scenes, list) or not scenes:
        raise RuntimeError("Project must contain at least one scene.")
    for index, scene in enumerate(scenes):
        if not isinstance(scene, dict) or not isinstance(scene.get("narration"), str):
            raise RuntimeError(f"Scene {index + 1} must contain a narration string.")
        if not scene["narration"].strip():
            raise RuntimeError(f"Scene {index + 1} narration cannot be empty.")
        hold = scene.get("hold_seconds", DEFAULT_HOLD_SECONDS)
        if not isinstance(hold, (int, float)) or hold < 0 or hold > 20:
            raise RuntimeError(f"Scene {index + 1} hold_seconds must be between 0 and 20.")

    width = project.get("width", 1280)
    height = project.get("height", 720)
    fps = project.get("fps", 30)
    if not isinstance(width, int) or width < 320 or width % 2:
        raise RuntimeError("width must be an even integer of at least 320.")
    if not isinstance(height, int) or height < 240 or height % 2:
        raise RuntimeError("height must be an even integer of at least 240.")
    if not isinstance(fps, (int, float)) or fps < 1 or fps > 60:
        raise RuntimeError("fps must be between 1 and 60.")
    rate = project.get("rate", 0)
    if not isinstance(rate, int) or rate < -10 or rate > 10:
        raise RuntimeError("rate must be an integer between -10 and 10.")
    return project, base


def synthesize_scenes(project: dict, temp_dir: Path) -> tuple[list[Path], list[float]]:
    voice = project.get("voice")
    if voice is not None and not isinstance(voice, str):
        raise RuntimeError("voice must be a string voice name or omitted for the Windows default.")
    jobs = []
    wave_paths = []
    for index, scene in enumerate(project["scenes"]):
        audio_path = temp_dir / f"scene-{index:04d}.wav"
        wave_paths.append(audio_path)
        jobs.append({"text": scene["narration"], "path": str(audio_path)})

    payload_path = temp_dir / "speech-jobs.json"
    payload_path.write_text(
        json.dumps(
            {"jobs": jobs, "voice": voice, "rate": project.get("rate", 0)},
            ensure_ascii=False,
        ),
        encoding="utf-8-sig",
    )
    escaped_path = str(payload_path).replace("'", "''")
    script = f"""
Add-Type -AssemblyName System.Speech
$payload = [System.IO.File]::ReadAllText('{escaped_path}', [System.Text.Encoding]::UTF8) | ConvertFrom-Json
$s = New-Object System.Speech.Synthesis.SpeechSynthesizer
try {{
  if ($payload.voice) {{ $s.SelectVoice($payload.voice) }}
  $s.Rate = [int]$payload.rate
  foreach ($job in $payload.jobs) {{
    $s.SetOutputToWaveFile($job.path)
    $s.Speak($job.text)
    $s.SetOutputToNull()
  }}
}} finally {{ $s.Dispose() }}
"""
    print(f"Synthesizing narration with {voice or 'the Windows default voice'}...")
    powershell(script)

    durations = []
    for index, (scene, audio_path) in enumerate(zip(project["scenes"], wave_paths)):
        if not audio_path.is_file() or audio_path.stat().st_size == 0:
            raise RuntimeError(f"Speech synthesis produced no audio for scene {index + 1}.")
        with wave.open(str(audio_path), "rb") as audio:
            params = audio.getparams()
            speech_duration = audio.getnframes() / audio.getframerate()
            silence_frames = round(float(scene.get("hold_seconds", DEFAULT_HOLD_SECONDS)) * audio.getframerate())
            if silence_frames:
                silence = b"\x00" * silence_frames * params.nchannels * params.sampwidth
                audio_data = audio.readframes(audio.getnframes()) + silence
            else:
                audio_data = audio.readframes(audio.getnframes())
        with wave.open(str(audio_path), "wb") as output:
            output.setparams(params)
            output.writeframes(audio_data)
        durations.append(speech_duration + silence_frames / params.framerate)
    return wave_paths, durations


def concatenate_audio(ffmpeg: str, wave_paths: list[Path], target: Path, temp_dir: Path) -> None:
    list_path = temp_dir / "audio-list.txt"
    lines = [f"file '{str(path).replace(chr(39), chr(39) + chr(92) + chr(39) + chr(39))}'" for path in wave_paths]
    list_path.write_text("\n".join(lines), encoding="utf-8")
    result = subprocess.run(
        [ffmpeg, "-hide_banner", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(list_path), "-c:a", "pcm_s16le", "-y", str(target)],
        text=True,
        encoding="utf-8",
        errors="replace",
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if result.returncode != 0:
        raise RuntimeError(f"FFmpeg could not combine narration: {result.stderr.strip()}")


def render_video(
    project: dict,
    base: Path,
    output_path: Path,
    wave_paths: list[Path],
    durations: list[float],
    ffmpeg: str,
) -> None:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError as error:
        raise RuntimeError("Install the local Python package with: python -m pip install playwright") from error

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="explainer-video-") as temp_name:
        temp_dir = Path(temp_name)
        audio_path = temp_dir / "narration.wav"
        concatenate_audio(ffmpeg, wave_paths, audio_path, temp_dir)

        width = project.get("width", 1280)
        height = project.get("height", 720)
        fps = float(project.get("fps", 30))
        command = [
            ffmpeg,
            "-hide_banner",
            "-loglevel",
            "error",
            "-f",
            "image2pipe",
            "-framerate",
            str(fps),
            "-vcodec",
            "png",
            "-i",
            "pipe:0",
            "-i",
            str(audio_path),
            "-c:v",
            "libx264",
            "-preset",
            "medium",
            "-crf",
            "20",
            "-pix_fmt",
            "yuv420p",
            "-c:a",
            "aac",
            "-b:a",
            "192k",
            "-af",
            "apad",
            "-shortest",
            "-movflags",
            "+faststart",
            "-y",
            str(output_path),
        ]

        print(f"Rendering {width}x{height} at {fps:g} fps to {output_path}...")
        with (temp_dir / "ffmpeg.log").open("wb") as ffmpeg_log:
            encoder = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=ffmpeg_log)
            try:
                global_start = 0.0
                with sync_playwright() as playwright:
                    browser = playwright.chromium.launch()
                    page = browser.new_page(viewport={"width": width, "height": height}, device_scale_factor=1)
                    page.goto((base / project["html"]).resolve().as_uri(), wait_until="load")
                    page.evaluate("document.fonts ? document.fonts.ready.then(() => true) : true")
                    has_renderer = page.evaluate("typeof window.renderAt === 'function'")
                    if not has_renderer:
                        raise RuntimeError(
                            "Animation HTML must define window.renderAt(sceneIndex, sceneTime, globalTime)."
                        )
                    frame_number = 0
                    for scene_index, scene_duration in enumerate(durations):
                        frame_count = math.ceil(scene_duration * fps)
                        print(f"Rendering scene {scene_index + 1}/{len(durations)} ({scene_duration:.1f}s)...")
                        for frame_index in range(frame_count):
                            scene_time = min(frame_index / fps, scene_duration)
                            global_time = global_start + scene_time
                            page.evaluate(
                                "([sceneIndex, sceneTime, globalTime]) => window.renderAt(sceneIndex, sceneTime, globalTime)",
                                [scene_index, scene_time, global_time],
                            )
                            frame = page.screenshot(type="png")
                            if encoder.stdin is None:
                                raise RuntimeError("FFmpeg closed the video input unexpectedly.")
                            encoder.stdin.write(frame)
                            frame_number += 1
                        global_start += scene_duration
                    browser.close()
                if encoder.stdin is not None:
                    encoder.stdin.close()
                return_code = encoder.wait(timeout=600)
                if return_code != 0:
                    log = (temp_dir / "ffmpeg.log").read_text(encoding="utf-8", errors="replace")
                    raise RuntimeError(f"FFmpeg encoding failed: {log.strip()}")
            except BaseException:
                if encoder.poll() is None:
                    encoder.kill()
                    encoder.wait()
                raise


def verify_video(ffprobe: str, path: Path, width: int, height: int) -> None:
    if not path.is_file() or path.stat().st_size == 0:
        raise RuntimeError("MP4 output is missing or empty.")
    result = subprocess.run(
        [ffprobe, "-v", "error", "-show_entries", "stream=codec_type,width,height", "-show_entries", "format=duration", "-of", "json", str(path)],
        text=True,
        encoding="utf-8",
        errors="replace",
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if result.returncode != 0:
        raise RuntimeError(f"ffprobe could not open the MP4: {result.stderr.strip()}")
    metadata = json.loads(result.stdout)
    streams = metadata.get("streams", [])
    video = next((stream for stream in streams if stream.get("codec_type") == "video"), None)
    audio = next((stream for stream in streams if stream.get("codec_type") == "audio"), None)
    if not video or not audio:
        raise RuntimeError("Rendered MP4 must contain both video and narration audio.")
    if video.get("width") != width or video.get("height") != height:
        raise RuntimeError("Rendered video dimensions do not match the requested size.")
    print(f"Verified MP4: {float(metadata['format']['duration']):.1f}s, {width}x{height}, video + audio")


def main() -> int:
    args = parse_args()
    if args.list_voices:
        try:
            list_voices()
            return 0
        except RuntimeError as error:
            print(f"Error: {error}", file=sys.stderr)
            return 1
    if not args.project:
        print("Error: provide a project JSON path or use --list-voices.", file=sys.stderr)
        return 2
    try:
        ffmpeg, ffprobe = require_tools()
        project_path = Path(args.project).resolve()
        project, base = load_project(project_path)
        output_path = (base / project["output"]).resolve() if not Path(project["output"]).is_absolute() else Path(project["output"]).resolve()
        with tempfile.TemporaryDirectory(prefix="explainer-speech-") as temp_name:
            wave_paths, durations = synthesize_scenes(project, Path(temp_name))
            render_video(project, base, output_path, wave_paths, durations, ffmpeg)
        verify_video(ffprobe, output_path, project.get("width", 1280), project.get("height", 720))
        print(f"Finished: {output_path}")
        return 0
    except (RuntimeError, OSError, ValueError, KeyError, subprocess.TimeoutExpired) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
