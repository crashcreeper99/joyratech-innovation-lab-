# JOYR ATECH — Launch Kit

A **research-stage** launch kit for Joyratech: a local-first Appraisal Vision inspection prototype, a public portfolio site, and engineering/business launch documentation. This does not indicate company registration, finished customer work, a certified diagnostic system, or a validated commercial service.

## Quick start (Windows 11)
1. Install Python 3.11 or newer.
2. From this folder: `python -m venv .venv`
3. Activate: `.venv\Scripts\activate`
4. Install: `pip install -r requirements.txt`
5. Run: `streamlit run app.py`
6. Add a real photograph, observations and measurements, then save and export an inspection.
7. Test: `python -m unittest discover -s tests -v`

Image data stays in memory and is not sent to an AI API; inspection text and image filenames are stored locally in SQLite. Do not upload client data, secrets, or unpublished inventions to public GitHub.

## Adjacent existing repositories
- [Embedded Learning](https://github.com/crashcreeper99/Embedded-learning)
- [Engineering Systems Lab](https://github.com/crashcreeper99/Engineering-Systems-Lab-)
- This [Joyratech Innovation Lab](https://github.com/crashcreeper99/joyratech-innovation-lab-)

## Included
- `app.py`: Streamlit UI with camera/photo capture, human-assisted evidence classification, SQLite save, report export.
- `joyra_core.py`: tested data model and report generator.
- `tests/`: core unit tests.
- `site/index.html`: static portfolio site.
- `docs/`: launch, research, sales and publishing plans.
- `templates/`: customer lead, expense and experiment CSV headers.

**Evidence policy:** a visible marking is an observation, not a verified component identity. A hypothesis is not a diagnosis. A software demonstration is not proof of a commercially deployable product.
