[![DOI](https://img.shields.io/badge/DOI-10.82901%2Fnemar.nm000668-blue)](https://doi.org/10.82901/nemar.nm000668)

# Evaluating task-evoked neurovascular coupling using integrated OPM-MEG and fNIRS imaging

This release contains raw OPM-MEG and continuous-wave fNIRS recordings made simultaneously while five healthy adults performed right-hand motor tasks. Head scans are not part of this copy.

[![Paper DOI](https://img.shields.io/badge/Paper%20DOI-10.1016%2Fj.neuroimage.2025.121644-blue)](https://doi.org/10.1016/j.neuroimage.2025.121644)

NEMAR BIDS release (BIDS 1.10.0) of Mendeley Data Version 1 (`10.17632/h52s5bvb43.1`, `CC-BY-4.0`): 40 recordings in total, made of 20 fNIRS runs (`.snirf`, `10.62 hours`) and the 20 concurrent OPM-MEG runs (`.fif`, `10.97 hours`), from `5` participants across `10` sessions.

## File inventory

Git lists **303 tracked files** in release 1.0.26 (`git ls-tree -r --name-only HEAD`). The participant directories contain 170 files, including 20 SNIRF and 20 FIF recordings. The other 133 files comprise 75 under `code/`, 43 under `derivatives/` and 15 elsewhere, including repository metadata and workflows.

The 20 SNIRF paths under `sub-*/` each have two revisions. Git history therefore contains **40 distinct SNIRF file objects under the participant directories**, 20 current and 20 superseded. The former `sourcedata/` directory accounts for another 20 historical SNIRF objects. These versions represent the same 20 fNIRS runs. The 20 current FIF files and 20 earlier source FIF files likewise represent 20 MEG runs. Only the current files contribute to the recording durations above.

## Study design

This dataset was acquired to non-invasively evaluate neurovascular coupling (NVC) in the human brain during voluntary motor tasks. Neural activity was measured with magnetoencephalography (MEG) using optically pumped magnetometers (OPM), and hemodynamic responses were measured using functional near-infrared spectroscopy (fNIRS) over left sensorimotor cortex during self-paced ball squeezing and sequential finger opposition.

## Citation

Tappayuthpijarn, Pichaya, Wojtkiewicz, Stanislaw, Sawosz, Piotr, Jazbinšek, Vojko, Liebert, Adam, Sander, Tilmann, & Marhl, Urban (2025). "Evaluating task-evoked neurovascular coupling using integrated OPM-MEG and fNIRS imaging" (Version 1). Mendeley Data, `doi:10.17632/h52s5bvb43.1` (https://data.mendeley.com/datasets/h52s5bvb43/1, CC-BY-4.0). Companion article: Tappayuthpijarn et al. (2026). Evaluating task-evoked neurovascular coupling using integrated OPM-MEG and fNIRS imaging. *NeuroImage*, 325, 121644 (https://doi.org/10.1016/j.neuroimage.2025.121644).

## Source

- Repository: Mendeley Data (`mendeley:h52s5bvb43`, Version 1, issued 2025-12-12)
- Dataset DOI: https://doi.org/10.17632/h52s5bvb43.1
- URL: https://data.mendeley.com/datasets/h52s5bvb43/1
- Creators (repository metadata): Tappayuthpijarn, Pichaya; Wojtkiewicz, Stanislaw; Sawosz, Piotr; Jazbinšek, Vojko; Liebert, Adam; Sander, Tilmann; Marhl, Urban
- Publication year: 2025
- Licence stated by the source: CC-BY-4.0 (https://creativecommons.org/licenses/by/4.0/legalcode)
- Associated paper (confirmed): https://doi.org/10.1016/j.neuroimage.2025.121644 (*NeuroImage*, 2026, Vol. 325, 121644)

## Licence and ethics

- Licence recorded for this deposit: `CC-BY-4.0` (matching the Creative Commons Attribution 4.0 International licence declared on Mendeley Data Version 1 `10.17632/h52s5bvb43.1`).
- Ethics approvals recorded in `dataset_description.json`: `"The study was approved by the PTB institutional review board (IRB) with ID 2021–2 and title “fNIRS-OPM imager”."` (verbatim from Tappayuthpijarn et al., 2026, Section 2.1, `doi:10.1016/j.neuroimage.2025.121644`).
- Informed consent (Tappayuthpijarn et al., 2026, Section 2.1): `"All participants were informed about the experimental procedures and provided written informed consent before participation."`

## At a glance

- 5 participants (`10` sessions total); `20` SNIRF recordings (`10.62 hours` total; `10` `task-ball` runs and `10` `task-finger` runs); in-house fibre-coupled continuous-wave fNIRS at 750 and 850 nm (`15` sources, `9` detectors, `81` source-detector pairs = `162` channels; nominally 15 Hz, `14.9477 Hz` in the sidecars, rounded to 14.95 Hz in the recording summary).
- `20` OPM-MEG FIF files (`10.97 hours` total; one per fNIRS run). Six recordings from 2024 have 41 channels per recording (38 magnetometer and 3 auxiliary channels) at 500 Hz. Of the 14 recordings from 2025, eight have 51 channels (48 magnetometer and 3 auxiliary) at 375 Hz and six have 57 channels (54 magnetometer and 3 auxiliary). Four of these six were sampled at 375 Hz and two at 750 Hz.

## Contents of this BIDS release and omitted upstream files

- Recordings included: 20 of 20 OPM-MEG FIF recordings and 20 of 20 fNIRS `.snirf` recordings across 5 participants (10.618 h of fNIRS and 10.967 h of MEG in total; 3 sessions each for two participants, 2 sessions for one participant, and 1 session each for two participants, with one `task-ball` and one `task-finger` run per session).
- Tasks (`task-*` BIDS entities): `ball` (self-paced rubber ball squeezing) and `finger` (sequential thumb-to-finger opposition), designed as 45 alternating 20 s task and 20 s rest blocks; the event tables mark 42 to 45 task blocks per run, except the shorter `sub-03` `ses-02` runs (28 for `ball`, 29 for `finger`). Rest onsets are marked only in the 2024 sessions (`1,133` total events across the 20 `*_events.tsv` tables).
- Signal type: raw continuous-wave light amplitude (`SNIRF dataType 1`, `162` channels per recording = `3,240` channel time series total; `channels.tsv` preserves upstream `V` units).
- Channel status: 31 of the 3,240 fNIRS channel series, in 5 of 20 recordings, receive too little light and are marked `bad`, with the reason in `status_description`. They are below 1% of the typical channel intensity in most of the recording, and neither of two tests finds a heartbeat. 27 of them are in the two runs of `sub-03` `ses-02`; the others are in `sub-02` `ses-01` (3) and `ses-02` (1). Two more are as weak and stay `good`; check them before use: `S7_D9 850` in `sub-03` `ses-02` `task-finger`, with a faint heartbeat, and `S11_D2 750` in `sub-02` `ses-02` `task-finger`, where the first test does not work.
- Not included: the 20 MEG event tables with their JSON sidecars, and the 10 `*_scans.tsv` tables.

## OPM-MEG recordings

- Files: `sub-*/ses-*/meg/*_meg.fif`, with `*_meg.json`, `*_channels.tsv` and `*_coordsystem.json`. Upstream label `run-01` is written `run-1`, as for the fNIRS files.
- The acquisition date was removed from the FIF headers. The FIF files retain the raw signals.
- Sensors (Mendeley Data record): March 2024 sessions used 18 QuSpin OPM sensors (16 dual-axis QZFM-Gen2, 2 triple-axis QZFM-Gen3); the 2025 sessions used the QuSpin Neuro-1 system with 18 triple-axis QZFM-Gen3 sensors. Two sensors served as references in 2024 and one in 2025 according to the source record. However, the files do not mark which channels these are, so all are listed as magnetometers.
- `Manufacturer` in `*_meg.json` is set to QuSpin, as stated in the source record; the upstream sidecars say "Elekta".
- Sensor positions: the FIF files contain no digitised head points or fiducials.
- Auxiliary channels: `stim1`-`stim3` (2024) or `AI 2`-`AI 4` (2025). The record describes them as a synchronisation channel from the fNIRS device, a trigger channel for the task command and a pressure channel, without saying which is which.
- Events: no `*_events.tsv` is provided next to the MEG files. The `*_events.tsv` in `nirs/` are timed on the fNIRS clock and must not be applied to the MEG files directly; use the auxiliary channels to align the two.

## Participants and reconciliation with Tappayuthpijarn et al. (2026)

- `participants.tsv` lists the 5 participants included in the public Mendeley Data deposit with `age` (28–63 years), `sex` (1 F, 4 M), `hand`, `weight`, and `height` copied from the upstream BIDS `participants.tsv`.
- Cohort size note: Tappayuthpijarn et al. (2026, Section 2.1 & Section 3) report 9 participants recorded across two measurement campaigns (3 measured in repeated sessions), of whom 4 were excluded (3 with fewer than 20 usable fNIRS channels and 1 with strong magnetic artifacts), leaving the 5 analysed participants (`10` sessions, `20` fNIRS runs) deposited by the authors on Mendeley Data.

## Conversion and timing

All 20 SNIRF files use the fixed placeholders `MeasurementDate="1985-01-01"` and `MeasurementTime="00:00:00"`. These values carry no acquisition timing information. The conversion retained the raw light amplitudes and relative time vectors. In the fNIRS event tables, value 1 marks rest and 2 marks the motor task. The sample column counts from zero. Two task-level JSON files describe the event columns in place of the 20 run-level fNIRS event sidecars at source.

## Code and derivatives

- `code/README` describes the fNIRS conversion, processing examples and original quality checks.
- The fNIRS and MEG quality summaries each count 20 recordings from five participants. The light-tier reports use the selection `subject_index < 3` for detailed plots. See `derivatives/neuralreport/report.html` for fNIRS and `derivatives/neuralreport-meg/report.html` for MEG.
- `derivatives/fnirs-montage/` contains the fNIRS montage projected onto fsaverage.
