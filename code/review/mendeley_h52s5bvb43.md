VERDICT: PASS
# QA review: mendeley_h52s5bvb43 (converter 4efc8a880f, no dataset config)

## Summary
The source is a flattened MNE-BIDS export: 20 SNIRF files (5 subjects, 1-3 sessions, tasks ball/finger), plus OPM-MEG .fif files and T1w images.
The SNIRFs were copied near-natively; only metaDataTags were rewritten. Data, time, channels, wavelengths (750/850 nm), CW-amplitude type/units (V, from
the source channels.tsv) and the source events.tsv all check out. I re-derived every event of all 20 runs from the SNIRF stim groups and they match.
Dates are reduced to day 01 and privacy is clean. There are no P0/P1 findings. Two P2 and three P3 follow-ups are below.

## Findings

### P2-1 README "Known gaps" contradicts the README's own paper line
- Evidence: the README Source section lists "Candidate paper (census link probable, not confirmed): doi:10.1016/j.neuroimage.2025.121644".
  Known gaps then says "no associated paper identified" (dataset_text.py:435-436, which fires when paper_doi() returns nothing; it only accepts
  `confirmed` links, dataset_text.py:67). The census `paper_link_evidence` cites the Mendeley record's own related link (type article,
  rel `derived_from`, that DOI), and the title matches exactly. dataset_description ReferencesAndLinks therefore omits the paper.
- Fix (config): add `"paper_doi": "10.1016/j.neuroimage.2025.121644"` (evidence: Mendeley related-link derived_from, census paper_link_evidence).
  This removes the false gap and adds the DOI to ReferencesAndLinks. Do not take the census `paper_doi` column (10.21105/joss.01896, the MNE-BIDS
  tool paper cited in the source README). The converter rightly ignored it.

### P2-2 Gate: when events come from a source events.tsv, the event-count check compares the file with itself (NEEDS_CODE)
- Evidence: convert.py:576-578 sets `events_expected = len(rows)` from the copied source events.tsv and `events_tsv = len(rows)`, so
  gate.py:96 (`expected != tsv`) cannot fail for these 20 runs. The independent check `events_tsv_onsets_in_stim` (convert.py:568-574) is
  computed but never gated.
- For this dataset I checked independently (h5py, all 20 runs): events.tsv rows = SNIRF stim rows for each run, sorted onsets agree within 1 ms,
  onset = sample/fs exactly, and trial_type is in {rest, task}. So there is no harm here, but the gate gives no evidence of its own.
- Fix (code): in gate.py, fail (or warn) when `events_tsv_onsets_in_stim < events_tsv` or `events_src != events_tsv` for runs with
  `events_from == source_events_tsv`.

### P3-3 Source BIDS sidecar detail dropped
- Source channels.tsv columns low_cutoff, high_cutoff, description and sampling_frequency are not carried over (bids_writer.py:100 keeps
  only status_description). The events `sample` column is kept, but task-*_events.json does not describe it, which causes the 20
  TSV_ADDITIONAL_COLUMNS_UNDEFINED warnings. The source per-run events.json had a description for it.
- Fix (code): carry the extra source channels.tsv columns, and merge the source events.json column descriptions into task-*_events.json.

### P3-4 `Manufacturer: "SNIRF"` is a placeholder
- It comes from the source nirs.json (MNE-BIDS default), not from a device statement. The census device is "Wearable/custom". The value is
  stated by the source, so it is not invented. Consider `sidecar_extra {"Manufacturer": "n/a"}` or a README note. Do not substitute a guessed vendor.

### P3-5 Coordinate frame is the MNE-BIDS default
- coordsystem.json says CapTrak, copied from the source (MNE-BIDS writes this by default). The source has no fiducials or landmarks, and the
  census class is (b) 3D positions in a subject/unstated frame. The README states both facts, which is acceptable. A sentence saying that no
  landmarks are provided would help users. RecordingDuration is n/fs (2016.77 s), while the source states 2016.70 s ((n-1)/fs). This is cosmetic.

## Checks performed
- Packet, gate_report, conversion_report summary, privacy.json (0 findings), subject_map (01..05 -> 01..05, plain codes) and validator.json
  (0 errors; warnings: recommended keys plus the `sample` column).
- Tree: 107 files; 5 subjects (census 5, BIDS participants); sessions sub-01 x3, sub-02 x2, sub-03 x3, sub-04 x1, sub-05 x1. 20 runs = 10 per
  task, matching the 10+10 source *_nirs.snirf files. No scans.tsv (it held acquisition times, so dropping it is correct).
- h5py on all 20 outputs: groups data1/probe/stim1-2/metaDataTags only; no aux. metaDataTags: SubjectID = BIDS label;
  MeasurementDate YYYY-MM-01 for every run; time 00:00:00Z; time[0] = 0. dataType 1, wavelengths [750, 850], data shape (n, 162).
- Gate code path: compare() reads the source file and the written output separately (convert.py:200-223, 507-536), so data_exact/time_equal
  are real evidence.
- Source metadata: participants.tsv is identical to the output (age/sex; hand/weight/height n/a). The source dataset_description is an
  MNE-BIDS placeholder, so the Name and Authors come correctly from DataCite. Licence CC-BY-4.0 is consistent with the census. The source
  README has only MNE-BIDS/fNIRS-BIDS/MEG-BIDS references, so the shortened DataCite description in the README is the only description.
- README statements checked against the packet and census: counts, hours 10.618, other-format inventory (fif 20, nii.gz 5), wavelengths,
  age range 28-63 and sex 1F/4M match. Only P2-1 conflicts.

## Not covered
- Byte-level comparison with the source (I relied on the converter's compare() and spot reads). The OPM-MEG/MRI content is not converted
  (stated in the README). I did not check for a duplicate on NEMAR/OpenNeuro (no network).
