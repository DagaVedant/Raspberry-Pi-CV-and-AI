# Pi Computer Vision and AI

64 mini projects I built on a Raspberry Pi 5 with its camera.

Browse them on the [website](https://dagavedant.github.io/Raspberry-Pi-CV-and-AI/), one page per theme. [TEXTBOOK.md](TEXTBOOK.md) links each project to the textbook lab it came from.

| Theme | Folder | Mini projects |
|---|---|---|
| Filters: change how the picture looks | [filters](filters) | 17 |
| Measure: measure what the camera sees | [measure](measure) | 13 |
| Automate: let the camera decide | [automate](automate) | 12 |
| AI: teach it, then test it | [ai](ai) | 17 |
| Booth: the finished photo booth | [booth](booth) | 5 |

Every mini project is a folder with a README and `code/main.py`; most also have their pictures. Each is rated Easy, Medium or Hard in `projects.json`, the one list of project metadata and run commands used by the launcher, the website build and `tools/make_plates.py`. To rebuild the website (pages, 404 page, robots.txt and sitemap.xml), run `python3 tools/build_site.py`.

## Run one

```bash
pip install -r requirements.txt
python3 "filters/blur and sharpen/code/main.py"
```

Shared code lives at the root: `camera_utils.py` and the `camera/` service. It reads `CAMERA_URL` (default `http://localhost:8090`) and `OLLAMA_URL` (default `http://localhost:11434`); set them if the camera or the local AI runs elsewhere, for example in Docker. The `apps/` folder holds the combined versions of each earlier group of projects.

## Launcher

`launcher.py` serves a menu page with a card for every mini project. Click a card to run it and see its camera view and controls on the same page. One project runs at a time.

```bash
python3 camera/app.py     # in one terminal
python3 launcher.py       # in another, then open http://<pi-address>:8000
```

To try it without a camera, add `--app-args "--source some-video.mp4"`.

## Deploy

The public website is the `site/` folder. GitHub Pages serves it at https://dagavedant.github.io/Raspberry-Pi-CV-and-AI/.

On a fresh copy of the repository, open Settings -> Pages and set Source to GitHub Actions once. The workflow in `.github/workflows/pages.yml` then publishes `site/` on every push to `main` that changes `site/**` or the workflow file. It runs as one all-at-once deploy. You can also start it by hand from the Actions tab (workflow "Deploy site", `workflow_dispatch`).

The canonical links, Open Graph tags, sitemap and 404 page use the `/Raspberry-Pi-CV-and-AI/` path. If the repository name or domain changes, update `SITE_BASE` and `SITE_URL` in `tools/build_site.py` and the links in this README before you rebuild.

To change the site:

1. Edit `projects.json`, `TEXTBOOK.md`, or the files in `site/` and `tools/build_site.py`.
2. Run `python3 tools/build_site.py` and check the output under `site/`.
3. Check the pages locally in a browser, then check `git diff`.
4. Commit the changes and push to `main`. The workflow deploys the new `site/` folder to GitHub Pages.
5. Check the live URL after the workflow finishes.

Static files such as `site/favicon.ico`, `site/favicon.svg`, `site/media/og-image.jpg` and `site/media/invisibility-cloak.jpg` are kept in `site/` with the other site files. The cloak image is a still made from the last frame of `filters/invisibility cloak/images/cloak.gif`. The top-left nav logo is `site/media/pi-logo.svg`, drawn from Simple Icons (CC0-1.0); the Raspberry Pi mark is a trademark of Raspberry Pi Ltd.

## Rollback

There is no staging environment. A rollback is a new commit on `main`:

```bash
git revert <commit>
git push origin main
```

The Pages workflow then deploys the reverted `site/` folder. Do not force push. If you need to check which version is live, look at the workflow runs under the Actions tab and the deployment history in the repository Settings, then wait for the Pages deploy to finish and check the live URL.
