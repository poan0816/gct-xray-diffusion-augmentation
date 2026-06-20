# Manifest Scope Note

`file_manifest.csv` and `sha256_manifest.txt` intentionally exclude themselves from the checksum scope. Including either file in its own checksum manifest would make the manifest unstable. All other files in `paper_freeze_20260619/` are hashed and listed.
