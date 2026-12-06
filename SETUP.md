# Setup

1. The repo must be named exactly `BlacklegCODE` (same as your username) and be **public**.
2. Upload everything in this folder (including the hidden `.github` folder) to the `main` branch.
3. Repo **Settings → Actions → General → Workflow permissions** → choose **Read and write permissions**.
4. Open the **Actions** tab and run **Update profile art** once (it also runs on every push and daily).
5. Optional but recommended: add a secret `PROFILE_TOKEN` (a personal access token, no special scopes needed) so private contributions show up if you enable them on your profile.

## Your photo (optional)
Right now the portrait is an ASCII "HR" monogram. To use your face:

    pip install pillow numpy rembg onnxruntime
    python scripts/prep_portrait.py path/to/photo.jpg
    python scripts/render_profile.py

Commit the new `ascii-portrait.svg` (the `work/` folder is not needed on GitHub). A plain, well-lit background works best.

## Edit your details
Everything personal lives at the top of `scripts/render_profile.py` (NAME, ROLES, TAGLINE, `_info_rows`, TECH).
After editing run `python scripts/render_profile.py` or just push, the workflow re-renders.
