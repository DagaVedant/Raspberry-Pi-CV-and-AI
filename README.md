# pi computer vision and ai

64 mini projects i built on a raspberry pi 5 with its camera.

you can browse them on the [website](https://dagavedant.github.io/Raspberry-Pi-CV-and-AI/), one page per theme. [TEXTBOOK.md](TEXTBOOK.md) links each project to the textbook lab it came from.

| theme | folder | mini projects |
|---|---|---|
| filters: change how the picture looks | [filters](filters) | 17 |
| measure: measure what the camera sees | [measure](measure) | 13 |
| automate: let the camera decide | [automate](automate) | 12 |
| ai: teach it, then test it | [ai](ai) | 17 |
| booth: the finished photo booth | [booth](booth) | 5 |

every mini project is a folder with a readme and `code/main.py`, and most also have their pictures. each one is rated easy, medium or hard in `projects.json`, which is the one list of project metadata and run commands used by the launcher, the website build and `tools/make_plates.py`. to rebuild the website (pages, 404 page, robots.txt and sitemap.xml), run `python3 tools/build_site.py`.

## run one

```bash
pip install -r requirements.txt
python3 "filters/blur and sharpen/code/main.py"
```

shared code lives at the root: `camera_utils.py` and the `camera/` service. it reads `CAMERA_URL` (default `http://localhost:8090`) and `OLLAMA_URL` (default `http://localhost:11434`). set them if the camera or the local ai runs somewhere else, for example in docker. the `apps/` folder holds the combined versions of each earlier group of projects.

## launcher

`launcher.py` serves a menu page with a card for every mini project. click a card to run it and see its camera view and controls on the same page. one project runs at a time.

```bash
python3 camera/app.py     # in one terminal
python3 launcher.py       # in another, then open http://<pi-address>:8000
```

to try it without a camera, add `--app-args "--source some-video.mp4"`.

## deploy

the public website is the `site/` folder. github pages serves it at https://dagavedant.github.io/Raspberry-Pi-CV-and-AI/.

on a fresh copy of the repository, open settings -> pages and set source to github actions once. after that, the workflow in `.github/workflows/pages.yml` publishes `site/` on every push to `main` that changes `site/**` or the workflow file. it runs as one all-at-once deploy. you can also start it by hand from the actions tab (workflow "deploy site", `workflow_dispatch`).

the canonical links, open graph tags, sitemap and 404 page use the `/Raspberry-Pi-CV-and-AI/` path. if the repository name or domain changes, update `SITE_BASE` and `SITE_URL` in `tools/build_site.py` and the links in this readme before you rebuild.

to change the site:

1. edit `projects.json`, `TEXTBOOK.md`, or the files in `site/` and `tools/build_site.py`.
2. run `python3 tools/build_site.py` and check the output under `site/`.
3. check the pages locally in a browser, then check `git diff`.
4. commit the changes and push to `main`. the workflow deploys the new `site/` folder to github pages.
5. check the live url after the workflow finishes.

static files like `site/favicon.ico`, `site/favicon.svg`, `site/media/og-image.jpg` and `site/media/invisibility-cloak.jpg` stay in `site/` with the other site files. the cloak image is a still made from the last frame of `filters/invisibility cloak/images/cloak.gif`. the top-left nav logo is `site/media/pi-logo.svg`, drawn from simple icons (cc0-1.0); the raspberry pi mark is a trademark of raspberry pi ltd.

## rollback

there's no staging environment. a rollback is just a new commit on `main`:

```bash
git revert <commit>
git push origin main
```

then the pages workflow deploys the reverted `site/` folder. don't force push. if you need to check which version is live, look at the workflow runs under the actions tab and the deployment history in the repository settings, then wait for the pages deploy to finish and check the live url.