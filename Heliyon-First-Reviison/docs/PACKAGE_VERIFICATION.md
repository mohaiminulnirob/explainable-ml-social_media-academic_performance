# Package verification — 6 October 2026

The package was assembled from the five explicitly identified reporting runs. Checks passed for:

- Complete code and markdown cell-source equality between all five original and packaged notebooks; only saved outputs and execution metadata were removed.
- All five original input SHA256 hashes and original notebook file hashes against the reporting manifest. Dataset 4 is included at the author's request; the other inputs were checked locally and are not redistributed.
- Python syntax for every notebook code cell and the new command-line/verification helpers; command-line help execution.
- Saved selected-model headline holdout metrics and ten completed outer splits per task.
- Included aggregate CSV headers: no row identifiers, student identifiers or individual prediction fields.
- Exclusion of other input records, split membership, row-level predictions, model binaries, private response letters and Prism instructions. The included Dataset 4 CSV is byte-identical to its reporting input.
- Per-file SHA256 receipt and a ZIP archive CRC check. Each packaged file is below GitHub's 100 MiB per-file limit.

No training, explanation generation or scientific analysis was rerun during assembly. The recorded dependency requirements have not been installed and tested in a new clean environment as part of this packaging pass. This verifies the package and the correspondence with saved results; it is not a claim of independent end-to-end reproduction.

The package contains the final reporting versions. Earlier submission code and development archives remain unchanged in the original workspace.
