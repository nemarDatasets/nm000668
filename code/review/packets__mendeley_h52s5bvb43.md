# Review packet: mendeley_h52s5bvb43

- cid: mendeley:h52s5bvb43 | family: snirf | census format: snirf | device: Wearable/custom | licence: CC-BY-4.0 | census hours 10.62 | census participants 5
- BIDS tree: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/work/mendeley_h52s5bvb43/bids
- converter snapshot: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/code/4efc8a880f/scripts/fnirs_bids (commit 4efc8a880f)
- dataset config: none (template defaults)

## Gate report
```json
{
 "id": "mendeley_h52s5bvb43",
 "validator": {
  "rc": 0,
  "errors": 0,
  "warnings": 511,
  "codes": {
   "warning:SIDECAR_KEY_RECOMMENDED": 400,
   "warning:JSON_KEY_RECOMMENDED": 91,
   "warning:TSV_ADDITIONAL_COLUMNS_UNDEFINED": 20
  },
  "schema": "1.2.7",
  "validator": null
 },
 "roundtrip": {
  "n": 20,
  "ok": 20,
  "data_exact": 20,
  "n_times_ok": 20,
  "time_equal": 20,
  "mne_ok": 20
 },
 "events": {
  "expected": 1133,
  "tsv": 1133,
  "src_stim_rows": 1133,
  "duplicate_rows": 0,
  "placeholder_rows": 0,
  "from_source_events_tsv": 20
 },
 "warnings": [],
 "privacy": {
  "n_files": 107,
  "findings": 0,
  "kinds": {},
  "tokens_checked": 0
 },
 "files": 107,
 "bytes": 751129319,
 "subjects": 5,
 "hours": 10.618,
 "verdict": "GATE_OK",
 "reasons": []
}
```
## Conversion report summary
- selected format snirf; formats seen {'snirf': 20, 'duplicates_by_fingerprint': 0}; selected 20; ok 20; fail 0; subjects 5 (census measured 5); hours 10.618; subject rules {'bids': 20}
- errors: 0
- first and last recordings (of 20):
  - {"bids": "sub-01/ses-01/nirs/sub-01_ses-01_task-ball_run-1_nirs.snirf", "n_times_src": 30146, "n_times_out": 30146, "n_ch_src": 162, "data_exact": true, "time_equal": true, "events_src": 91, "events_tsv": 91, "events_from": "source_events_tsv", "fs": 14.9477, "duration_s": 2016.77, "pos_dim": 3, "mne_ok": true, "edits": {"subject_id": 1, "date": 1, "dropped_tags": 0, "kept_tags": 4, "extra_nirs_blocks": 0, "renamed_block": 0}, "notes": [], "types": {"NIRSCWAMPLITUDE": 162}}
  - {"bids": "sub-01/ses-01/nirs/sub-01_ses-01_task-finger_run-1_nirs.snirf", "n_times_src": 29959, "n_times_out": 29959, "n_ch_src": 162, "data_exact": true, "time_equal": true, "events_src": 91, "events_tsv": 91, "events_from": "source_events_tsv", "fs": 14.9477, "duration_s": 2004.26, "pos_dim": 3, "mne_ok": true, "edits": {"subject_id": 1, "date": 1, "dropped_tags": 0, "kept_tags": 4, "extra_nirs_blocks": 0, "renamed_block": 0}, "notes": [], "types": {"NIRSCWAMPLITUDE": 162}}
  - {"bids": "sub-01/ses-02/nirs/sub-01_ses-02_task-ball_run-1_nirs.snirf", "n_times_src": 29899, "n_times_out": 29899, "n_ch_src": 162, "data_exact": true, "time_equal": true, "events_src": 91, "events_tsv": 91, "events_from": "source_events_tsv", "fs": 14.9477, "duration_s": 2000.24, "pos_dim": 3, "mne_ok": true, "edits": {"subject_id": 1, "date": 1, "dropped_tags": 0, "kept_tags": 4, "extra_nirs_blocks": 0, "renamed_block": 0}, "notes": [], "types": {"NIRSCWAMPLITUDE": 162}}
  - {"bids": "sub-05/ses-01/nirs/sub-05_ses-01_task-ball_run-1_nirs.snirf", "n_times_src": 29541, "n_times_out": 29541, "n_ch_src": 162, "data_exact": true, "time_equal": true, "events_src": 45, "events_tsv": 45, "events_from": "source_events_tsv", "fs": 14.9477, "duration_s": 1976.29, "pos_dim": 3, "mne_ok": true, "edits": {"subject_id": 1, "date": 1, "dropped_tags": 0, "kept_tags": 4, "extra_nirs_blocks": 0, "renamed_block": 0}, "notes": [], "types": {"NIRSCWAMPLITUDE": 162}}
  - {"bids": "sub-05/ses-01/nirs/sub-05_ses-01_task-finger_run-1_nirs.snirf", "n_times_src": 29898, "n_times_out": 29898, "n_ch_src": 162, "data_exact": true, "time_equal": true, "events_src": 45, "events_tsv": 45, "events_from": "source_events_tsv", "fs": 14.9477, "duration_s": 2000.18, "pos_dim": 3, "mne_ok": true, "edits": {"subject_id": 1, "date": 1, "dropped_tags": 0, "kept_tags": 4, "extra_nirs_blocks": 0, "renamed_block": 0}, "notes": [], "types": {"NIRSCWAMPLITUDE": 162}}
- aggregates over recordings: {'data_exact': 20, 'time_equal': 20, 'mne_ok': 20, 'optodes_differ_from_first_run': 0, 'pos_dim_3': 20, 'events_from_source_events_tsv': 20}

## Tree (top level + first subject; tree total 107 files)
- README
- code
- dataset_description.json
- participants.json
- participants.tsv
- sub-01
- sub-02
- sub-03
- sub-04
- sub-05
- task-ball_events.json
- task-finger_events.json
- sub-01/ses-03/nirs/sub-01_ses-03_task-finger_run-1_nirs.snirf
- sub-01/ses-03/nirs/sub-01_ses-03_task-finger_run-1_events.tsv
- sub-01/ses-03/nirs/sub-01_ses-03_task-finger_run-1_nirs.json
- sub-01/ses-03/nirs/sub-01_ses-03_task-ball_run-1_nirs.json
- sub-01/ses-03/nirs/sub-01_ses-03_coordsystem.json
- sub-01/ses-03/nirs/sub-01_ses-03_task-ball_run-1_nirs.snirf
- sub-01/ses-03/nirs/sub-01_ses-03_task-ball_run-1_events.tsv
- sub-01/ses-03/nirs/sub-01_ses-03_optodes.tsv
- sub-01/ses-03/nirs/sub-01_ses-03_task-finger_run-1_channels.tsv
- sub-01/ses-03/nirs/sub-01_ses-03_task-ball_run-1_channels.tsv
- sub-01/ses-01/nirs/sub-01_ses-01_task-finger_run-1_nirs.json
- sub-01/ses-01/nirs/sub-01_ses-01_task-finger_run-1_nirs.snirf
- sub-01/ses-01/nirs/sub-01_ses-01_coordsystem.json

## dataset_description.json
```
{
  "Name": "Evaluating task-evoked neurovascular coupling using integrated OPM-MEG and fNIRS imaging",
  "BIDSVersion": "1.10.0",
  "DatasetType": "raw",
  "License": "CC-BY-4.0",
  "Authors": [
    "Tappayuthpijarn, Pichaya",
    "Wojtkiewicz, Stanislaw",
    "Sawosz, Piotr",
    "Jazbinšek, Vojko",
    "Liebert, Adam",
    "Sander, Tilmann",
    "Marhl, Urban"
  ],
  "ReferencesAndLinks": [
    "https://doi.org/10.17632/h52s5bvb43",
    "https://data.mendeley.com/datasets/h52s5bvb43"
  ],
  "GeneratedBy": [
    {
      "Name": "fnirs_bids converter (ieeg-discovery-agent, scripts/fnirs_bids)",
      "Version": "4efc8a880f",
      "CodeURL": "https://github.com/bruAristimunha/ieeg-discovery-agent/tree/fnirs-bids/scripts/fnirs_bids",
      "Description": "Conversion of the public release to BIDS-NIRS for a private NEMAR copy"
    }
  ],
  "SourceDatasets": [
    {
      "DOI": "doi:10.17632/h52s5bvb43",
      "URL": "https://data.mendeley.com/datasets/h52s5bvb43"
    }
  ],
  "HowToAcknowledge": "Please cite the original data release (see SourceDatasets)."
}

```
## participants.tsv
```
participant_id	age	sex	hand	weight	height
sub-01	58	m	n/a	n/a	n/a
sub-02	32	m	n/a	n/a	n/a
sub-03	63	m	n/a	n/a	n/a
sub-04	31	m	n/a	n/a	n/a
sub-05	28	f	n/a	n/a	n/a

```
## participants.json
```
{
  "participant_id": {
    "Description": "BIDS subject label (source code kept when it is a plain code; otherwise replaced by p### to avoid identifying names)"
  },
  "age": {
    "Description": "Age as given in the source (participants.tsv, or the recording file header)",
    "Units": "year"
  },
  "sex": {
    "Description": "Sex as given in the source"
  },
  "hand": {
    "Description": "hand as given in the source per-subject table or folder layout"
  },
  "weight": {
    "Description": "weight as given in the source per-subject table or folder layout"
  },
  "height": {
    "Description": "height as given in the source per-subject table or folder layout"
  }
}

```
## README
```
# Evaluating task-evoked neurovascular coupling using integrated OPM-MEG and fNIRS imaging

Private NEMAR copy of a public fNIRS data release, converted to BIDS-NIRS (BIDS 1.10, SNIRF). It is not for publication by this deposit; please obtain and cite the original release.

## Original description (repository metadata, shortened)

This dataset was acquired to non-invasively evaluate neurovascular coupling (NVC) in the human brain during voluntary motor tasks. Neural activity was measured with magnetoencephalography (MEG) using optically pumped magnetometers (OPM), and hemodynamic responses were measured using functional [...]

## Source

- Repository: mendeley (mendeley:h52s5bvb43)
- Dataset DOI: https://doi.org/10.17632/h52s5bvb43
- URL: https://data.mendeley.com/datasets/h52s5bvb43
- Creators (repository metadata): Tappayuthpijarn, Pichaya; Wojtkiewicz, Stanislaw; Sawosz, Piotr; Jazbinšek, Vojko; Liebert, Adam; Sander, Tilmann; Marhl, Urban
- Publication year: 2025
- Licence stated by the source: CC-BY-4.0 (https://creativecommons.org/licenses/by/4.0/legalcode)
- Candidate paper (census link probable, not confirmed): doi:10.1016/j.neuroimage.2025.121644 (Evaluating task-evoked neurovascular coupling using integrated OPM-MEG and fNIRS imaging)

## Contents of this copy

- Recordings converted: 20 of 20 selected (snirf files in the release); subjects: 5; total duration: 10.618 h.
- fNIRS recording files found by the census, by format: {'snirf': 20}. Only the snirf files were converted.
- Other files in the release, not converted (file type: count, from the census inventory): {'fif': 20, 'nii.gz': 5, '': 1}. They stay available from the source repository.
- Tasks (BIDS task labels): ball, finger.
- Device (census): Wearable/custom.
- Wavelengths (census, nm): 750; 850.
- Signal type: channels.tsv type/units/status of 20 runs are those stated by the source BIDS channels.tsv (the SNIRF dataType is kept as exported by the authors).

## Participants

- participants.tsv lists the 5 converted subjects. Columns age, sex, hand, weight, height come from the source participants.tsv or the recording file headers (5 subjects).
- Census value, age range: 28.0-63.0 years (source: BIDS participants.tsv).
- Census value, sex split: 1 F / 4 M (source: BIDS participants.tsv).

## Conversion

- SNIRF files were copied object by object (signals, time, probe, stimuli and auxiliary groups unchanged). Only /nirs/metaDataTags was rewritten: SubjectID set to the BIDS label, MeasurementDate reduced to year-month-01 (or set to unknown when the tag held no date), and tags outside a technical allow-list (units, manufacturer, model, software version, measurement time of day) dropped.
- Subject labels: plain source codes are kept; other source codes (names, initials, dates in folder names) are replaced by p###. The source-file -> BIDS mapping is kept by the depositor and not included.
- No signal was filtered, resampled, cropped or rescaled. The conversion was checked by re-reading every output SNIRF and comparing samples, time vector and channel list with the source file (all equal), and by counting events independently in the source.
- 20 of 20 converted files open with mne.io.read_raw_snirf (MNE-Python).
- Original files are not included under sourcedata/ in this copy (they keep acquisition dates and source folder names that this copy removes); they remain available from the source repository.

## Optode positions

- Positions stored in the source files were kept as they are (dimensions seen: [3]); coordsystem.json carries the coordinate system stated by the source BIDS coordsystem.json.
- Census position class: (b) 3D positions, subject/unstated frame.

## Events

- 1133 events over all runs, one events.tsv per run with events; trial_type is the stimulus name in the source file.
- For 20 runs the source BIDS events.tsv was copied as is (it is the curated event list).
- Condition labels found by the census: task; rest.

## Known gaps

- no associated paper identified.


```
## sample sub-01/ses-01/nirs/sub-01_ses-01_task-ball_run-1_nirs.json
```
{
  "TaskName": "ball",
  "SamplingFrequency": 14.9477,
  "NIRSChannelCount": 162,
  "NIRSSourceOptodeCount": 15,
  "NIRSDetectorOptodeCount": 9,
  "RecordingDuration": 2016.77,
  "RecordingType": "continuous",
  "Manufacturer": "SNIRF",
  "PowerLineFrequency": "n/a",
  "SoftwareFilters": "n/a",
  "EEGChannelCount": 0,
  "EOGChannelCount": 0,
  "ECGChannelCount": 0,
  "EMGChannelCount": 0,
  "MiscChannelCount": 0,
  "TriggerChannelCount": 0
}

```
## sample sub-01/ses-01/nirs/sub-01_ses-01_task-ball_run-1_channels.tsv
```
name	type	source	detector	wavelength_nominal	units	status	status_description
S1_D1 750	NIRSCWAMPLITUDE	S1	D1	750.0	V	good	n/a
S1_D1 850	NIRSCWAMPLITUDE	S1	D1	850.0	V	good	n/a
S1_D2 750	NIRSCWAMPLITUDE	S1	D2	750.0	V	good	n/a
S1_D2 850	NIRSCWAMPLITUDE	S1	D2	850.0	V	good	n/a
S1_D4 750	NIRSCWAMPLITUDE	S1	D4	750.0	V	good	n/a
S1_D4 850	NIRSCWAMPLITUDE	S1	D4	850.0	V	good	n/a
S2_D1 750	NIRSCWAMPLITUDE	S2	D1	750.0	V	good	n/a
S2_D1 850	NIRSCWAMPLITUDE	S2	D1	850.0	V	good	n/a
S2_D2 750	NIRSCWAMPLITUDE	S2	D2	750.0	V	good	n/a
S2_D2 850	NIRSCWAMPLITUDE	S2	D2	850.0	V	good	n/a
S2_D3 750	NIRSCWAMPLITUDE	S2	D3	750.0	V	good	n/a
S2_D3 850	NIRSCWAMPLITUDE	S2	D3	850.0	V	good	n/a
S2_D4 750	NIRSCWAMPLITUDE	S2	D4	750.0	V	good	n/a
S2_D4 850	NIRSCWAMPLITUDE	S2	D4	850.0	V	good	n/a
S2_D5 750	NIRSCWAMPLITUDE	S2	D5	750.0	V	good	n/a
S2_D5 850	NIRSCWAMPLITUDE	S2	D5	850.0	V	good	n/a
S3_D1 750	NIRSCWAMPLITUDE	S3	D1	750.0	V	good	n/a
S3_D1 850	NIRSCWAMPLITUDE	S3	D1	850.0	V	good	n/a
S3_D2 750	NIRSCWAMPLITUDE	S3	D2	750.0	V	good	n/a
S3_D2 850	NIRSCWAMPLITUDE	S3	D2	850.0	V	good	n/a
S3_D3 750	NIRSCWAMPLITUDE	S3	D3	750.0	V	good	n/a
S3_D3 850	NIRSCWAMPLITUDE	S3	D3	850.0	V	good	n/a
S3_D5 750	NIRSCWAMPLITUDE	S3	D5	750.0	V	good	n/a
S3_D5 850	NIRSCWAMPLITUDE	S3	D5	850.0	V	good	n/a
S3_D6 750	NIRSCWAMPLITUDE	S3	D6	750.0	V	good	n/a
S3_D6 850	NIRSCWAMPLITUDE	S3	D6	850.0	V	good	n/a
S4_D2 750	NIRSCWAMPLITUDE	S4	D2	750.0	V	good	n/a
S4_D2 850	NIRSCWAMPLITUDE	S4	D2	850.0	V	good	n/a
S4_D3 750	NIRSCWAMPLITUDE	S4	D3	750.0	V	good	n/a
S4
```
## sample sub-01/ses-01/nirs/sub-01_ses-01_task-ball_run-1_events.tsv
```
onset	duration	trial_type	value	sample
141.42659786897636	20.0	rest	1	2114
162.23249755547192	20.0	task	2	2425
182.50319725003195	20.0	rest	1	2728
202.77389694459194	20.0	task	2	3031
223.04459663915193	20.0	rest	1	3334
243.24839633471998	20.0	task	2	3636
263.51909602928	20.0	rest	1	3939
283.78979572384	20.0	task	2	4242
303.99359541940805	20.0	rest	1	4544
324.26429511396805	20.0	task	2	4847
344.53499480852804	20.0	rest	1	5150
364.73879450409606	20.0	task	2	5452
385.00949419865606	20.0	rest	1	5755
405.28019389321605	20.0	task	2	6058
425.55089358777605	20.0	rest	1	6361
445.7546932833441	20.0	task	2	6663
466.0253929779041	20.0	rest	1	6966
486.2960926724641	20.0	task	2	7269
506.4998923680322	20.0	rest	1	7571
526.7705920625922	20.0	task	2	7874
547.0412917571522	20.0	rest	1	8177
567.3119914517122	20.0	task	2	8480
587.5157911472802	20.0	rest	1	8782
607.7864908418402	20.0	task	2	9085
628.0571905364002	20.0	rest	1	9388
648.2609902319682	20.0	task	2	9690
668.5316899265283	20.0	rest	1	9993
688.8023896210883	20.0	task	2	10296
709.0730893156483	20.0	rest	1	10599
729.2768890112163	20.0	task	2	10901
749.5475887057763	20.0	rest	1	11204
769.8182884003363	20.0	task	2	11507
790.0220880959043	20.0	rest	1	11809
810.2927877904643	20.0	task	2	12112
830.5634874850243	20.0	rest	1	12415
850.8341871795843	20.0	task	2	12718
871.0379868751525	20.0	rest	1	13020
891.3086865697124	20.0	task	2	13323
911.5793862642724	20.0	rest	1	13626
931.7831859598405	20.0	task	2	13928
952.0538856544005	20.0	rest	1	14231
972
```
## sample sub-01/ses-01/nirs/sub-01_ses-01_optodes.tsv
```
name	type	x	y	z
S1	source	-0.02905	0.0264385	0.0784759
S2	source	-0.0337419	0.00944332	0.0793365
S3	source	-0.0364938	-0.0115601	0.0793041
S4	source	-0.03787	-0.0314058	0.0783245
S5	source	-0.0454653	0.0302945	0.0683633
S6	source	-0.051027	0.0108782	0.0684095
S7	source	-0.0533792	-0.00930472	0.0683931
S8	source	-0.0541805	-0.0306617	0.0683858
S9	source	-0.0589003	0.031727	0.0545834
S10	source	-0.0657976	0.0124401	0.0545454
S11	source	-0.0681152	-0.00770624	0.0546604
S12	source	-0.0690407	-0.0293637	0.0546938
S13	source	-0.0697113	0.0328652	0.0372043
S14	source	-0.076051	0.0134478	0.0372261
S15	source	-0.0797764	-0.00655461	0.0372306
D1	detector	-0.0401394	0.0182143	0.0745145
D2	detector	-0.0440083	-0.000115617	0.0744781
D3	detector	-0.04526	-0.0191251	0.0745036
D4	detector	-0.0566642	0.0196664	0.0618319
D5	detector	-0.0603649	0.00157879	0.0619359
D6	detector	-0.0614909	-0.0167841	0.0618896
D7	detector	-0.0688541	0.0227987	0.0462107
D8	detector	-0.0734308	0.00305721	0.0462792
D9	detector	-0.0754062	-0.0175426	0.0463116

```
## sample sub-01/ses-01/nirs/sub-01_ses-01_coordsystem.json
```
{
  "NIRSCoordinateSystem": "CapTrak",
  "NIRSCoordinateUnits": "m",
  "NIRSCoordinateSystemDescription": "The X-axis goes from the left preauricular point (LPA) through the right preauricular point (RPA). The Y-axis goes orthogonally to the X-axis through the nasion (NAS). The Z-axis goes orthogonally to the XY-plane through the vertex of the head. This corresponds to a \"RAS\" orientation with the origin of the coordinate system approximately between the ears. See Appendix VIII in the BIDS specification."
}

```
