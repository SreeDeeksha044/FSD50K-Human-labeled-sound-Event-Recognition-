# Multi-Speaker Audio Processing & Analysis: Custom Dataset vs FSD50K

## Overview
A Python Flask-based application developed for custom human speech dataset creation, audio merging, and speaker overlap analysis.

We independently created our own human speech dataset containing 472 WAV recordings. The developed application was also tested using relevant recordings from the publicly available FSD50K dataset. Both datasets demonstrated similar functionality and processing behavior.

## Key Features
- Independently created human speech dataset.
- Speaker-based audio selection using labels (1, 2, 3, and 4).
- Random selection and merging of two audio recordings.
- Generation of overlapping and non-overlapping audio.
- Automatic metadata updates after audio generation.
- Comparison of processing behavior using custom and FSD50K datasets.

## Dataset Comparison
Our custom human speech dataset was evaluated alongside relevant recordings from the FSD50K open dataset. The application demonstrated similar processing behavior with both datasets.

**Custom Dataset:** 472 WAV recordings created independently.

**Reference Dataset:** [FSD50K – Open Audio Dataset](https://zenodo.org/records/4060432)

## Metadata
Automatically records:
- Number of speakers
- Speaker labels
- Source audio files
- Overlap type (overlapping/non-overlapping)

## Programming Language: Python

- Web Framework: Flask
- Frontend: HTML, CSS, JavaScript
- Audio Processing: FFmpeg 8.1
- Data Management: Excel (Metadata Management)

## Project Structure
├── all_wav_files/
├── static/
├── templates/
├── uploads/
├── app.py
├── metadata.xlsx
├── requirements.txt
└── README.md
