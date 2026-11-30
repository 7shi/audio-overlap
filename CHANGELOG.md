# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.2.0] - 2026-11-30

### Changed

- The minimum overlap is now adaptive when `--min-overlap` is omitted: if no credible match is found at the initial threshold, it is halved down to a floor so that overlaps shorter than expected are detected. Results that match at the initial threshold are unchanged.
- `file1_duration` is now taken from the first audio stream instead of the container, so the overlap range of `file1` is measured on its audio timeline even when its video track runs slightly longer. `file2_duration` still reports the full container duration.
- `ffmpeg_example_2` now trims `file1` video at the end of its audio, avoiding a short duplicated video segment when the video outlasts the audio.

### Added

- `--min-overlap-floor` option (default 0.25 seconds) to set the lowest threshold tried by the adaptive minimum overlap.
- `min_overlap` output field showing the threshold used for the accepted match.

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
