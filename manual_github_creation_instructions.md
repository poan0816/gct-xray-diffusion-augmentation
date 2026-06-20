# Manual GitHub Creation Instructions

GitHub CLI authentication is not currently valid in this environment. The author should create and push the repository manually:

1. Create a public GitHub repository named:

   `gct-xray-diffusion-augmentation`

2. From the local release repository directory:

   `github_release_gct_diffusion_20260620`

3. Run:

```bash
git remote add origin https://github.com/<USERNAME>/gct-xray-diffusion-augmentation.git
git branch -M main
git push -u origin main
```

4. After the repository URL is available, replace `[GITHUB_URL]` in the manuscript declaration files.
