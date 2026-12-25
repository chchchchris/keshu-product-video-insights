#!/usr/bin/env python3
"""Probe a local clip or sample a bounded interval. Requires FFprobe and, for sampling, FFmpeg."""
import argparse
import json
import math
from pathlib import Path
import re
import shutil
import subprocess
import tempfile


def seconds(value):
    if not re.fullmatch(r"\d{2,}:[0-5]\d:[0-5]\d(?:\.\d{1,6})?", value):
        raise argparse.ArgumentTypeError("Use HH:MM:SS or HH:MM:SS.fff")
    h, m, s = value.split(":")
    result = float(h) * 3600 + int(m) * 60 + float(s)
    if not math.isfinite(result):
        raise argparse.ArgumentTypeError("Time is out of range")
    return result


def clock(us):
    h, rem = divmod(us, 3600000000)
    m, rem = divmod(rem, 60000000)
    s, frac = divmod(rem, 1000000)
    return f"{h:02d}:{m:02d}:{s:02d}.{frac:06d}".rstrip("0").rstrip(".")


def run(program, *args):
    if not shutil.which(program):
        raise ValueError(f"{program} missing. Install FFmpeg with FFprobe or use native playback.")
    result = subprocess.run([program, *args], capture_output=True, text=True, errors="replace")
    if result.returncode:
        raise ValueError(f"{program} failed. {result.stderr.strip()[-600:]}")
    return result


def probe(path):
    if not path.is_file():
        raise ValueError("Provide an accessible local video file.")
    info = json.loads(run(
        "ffprobe", "-v", "error", "-protocol_whitelist", "file", "-show_entries",
        "format=duration,start_time:stream=index,codec_type,codec_name,width,height:"
        "stream_disposition=attached_pic", "-of", "json", str(path)
    ).stdout)
    streams = info.get("streams", [])
    video = next((s for s in streams if s.get("codec_type") == "video"
                  and not s.get("disposition", {}).get("attached_pic")), None)
    if not video:
        raise ValueError("No video stream. Use audio or transcript-only analysis if available.")
    fmt = info.get("format", {})
    return {"file": path.name, "duration_seconds": fmt.get("duration"),
            "format_start_seconds": fmt.get("start_time"), "video_stream": video,
            "audio_streams": sum(s.get("codec_type") == "audio" for s in streams)}


def sample(path, meta, args):
    # Keep original presentation timing relative to media start, even after seeking.
    # Read the decoded integer PTS in microseconds instead of inventing times from frame numbers.
    vf = (f"select='gte(t,{args.start})*lt(t,{args.end})*"
          f"(isnan(prev_selected_t)+gte(t-prev_selected_t,{args.step}-0.0000001))',"
          "scale='min(iw,1280)':-2,settb=AVTB,showinfo=checksum=0")
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=args.out.parent) as folder:
        log = run("ffmpeg", "-nostdin", "-hide_banner", "-nostats", "-xerror",
                  "-protocol_whitelist", "file", "-copyts", "-start_at_zero",
                  "-ss", str(args.start), "-to", str(args.end), "-i", str(path),
                  "-map", f"0:{meta['video_stream']['index']}", "-an", "-sn", "-dn",
                  "-vf", vf, "-fps_mode", "passthrough", "-q:v", "2",
                  str(Path(folder) / "frame-%08d.jpg")).stderr
        pts = [int(t) for t in re.findall(r"Parsed_showinfo_\d+[^\n]*?\bn:\s*\d+\s+pts:\s*(-?\d+)", log)]
        frames = sorted(Path(folder).glob("frame-*.jpg"))
        if not frames:
            raise ValueError("No frames in that interval. Check duration and media start.")
        if len(pts) != len(frames) or any(b <= a for a, b in zip(pts, pts[1:])):
            raise ValueError("Frame times cannot be verified. Inspect the interval in a player.")
        if any(t < round(args.start * 1e6) or t >= round(args.end * 1e6) for t in pts):
            raise ValueError("Unexpected frame timing. Verify time in a player.")
        meta.update(start=args.start, end_exclusive=args.end, minimum_step=args.step,
                    time_basis="Presentation time relative to media start. Sampled frames only.",
                    frames=[{"file": f.name, "time": clock(t)} for f, t in zip(frames, pts)])
        args.out.mkdir(exist_ok=False)
        for frame in frames:
            frame.rename(args.out / frame.name)
        (args.out / "manifest.json").write_text(
            json.dumps(meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Saved {len(pts)} sampled frames and manifest.json in {args.out}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path)
    parser.add_argument("--out", type=Path, help="new directory, required with --start and --end")
    parser.add_argument("--start", type=seconds, help="first time, HH:MM:SS[.fff]")
    parser.add_argument("--end", type=seconds, help="exclusive end, HH:MM:SS[.fff]")
    parser.add_argument("--step", type=float, help="minimum seconds between samples (default 1)")
    args = parser.parse_args()
    try:
        path = args.video.expanduser().resolve()
        meta = probe(path)
        if all(x is None for x in (args.out, args.start, args.end, args.step)):
            print(json.dumps(meta, indent=2, ensure_ascii=False))
            return
        if args.out is None or args.start is None or args.end is None or args.end <= args.start:
            parser.error("Supply --out, --start and a later --end together.")
        if args.out.exists():
            parser.error("Output already exists. Choose a new directory.")
        if args.step is None:
            args.step = 1.0
        if not math.isfinite(args.step) or args.step <= 0:
            parser.error("--step must be positive and finite.")
        sample(path, meta, args)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
