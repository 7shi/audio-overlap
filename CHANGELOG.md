# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.1.0] - 2026-11-30

### Added

- `audio-overlap` command that detects the overlapping audio region between the end of one media file and the start of another, using audio only.
- Overlap detection based on normalized cross-correlation computed via FFT, with per-lag normalization over the actual overlapping support and a coarse-to-fine search (default 4 kHz coarse, 16 kHz refinement).
- Report of input durations, overlap ranges in both files, relative offset, overlap duration, and `score` / `confidence` quality indicators.
- Three example `ffmpeg` merge commands (cut `file1`, trim `file2`, or keep 3 seconds of overlap) printed alongside the result; they are not executed.
- Tuning options: `--expected-overlap`, `--search-window`, `--min-overlap`, `--coarse-sample-rate`, `--fine-sample-rate`, `--refine-margin`, `--min-score`, and `--min-confidence`.
- Audio extraction and duration probing through system `ffmpeg` / `ffprobe`.
- `README.md` with installation and usage, and `ALGORITHM.md` explaining the underlying mathematics.
- pytest test suite and a `Makefile` target to generate synthetic WAV fixtures.
