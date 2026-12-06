# Setup

1. Create or use the GitHub profile repository named `BlacklegCODE` (the repository name must match your username).
2. Upload the contents of this folder to the repository's `main` branch.
3. In **Settings → Secrets and variables → Actions**, add a repository secret named `PROFILE_TOKEN` if the contribution calendar cannot be fetched with the workflow's default token. Use a GitHub personal access token with permission to read your public user data.
4. Open **Actions** and run **Update profile art** once if it does not start automatically after the upload.

The profile art keeps placeholders instead of displaying another person's statistics until your own GitHub data is fetched. The daily workflow refreshes the profile statistics and contribution visuals.
