# Release Audit Report

Status: PASS

Checks performed:

- Files larger than 20 MB.
- Local path labels and external-source directory labels.
- Credential-like filenames and text patterns, with policy-file allowlisting.
- Image files outside allowed statistical-figure directories.
- Model weights, archives, raw image directories, checkpoint/log/cache directories.

Summary:

- Large files: 0
- Path leaks: 0
- Restricted text findings: 0
- Image-location findings: 0
- Model-weight files: 0
- Archive files: 0
- Disallowed directory-name findings: 0
