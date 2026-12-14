# SocialLens — Social Media Data Analytics

**BCA V Semester | Data Analytics Project**

A responsive, static dashboard about social media use across generations, its effects on everyday life, positive contributions, and risks.

## Important data disclosure
The dashboard's displayed figures and the included CSV are **synthetic demonstration data**. They are not collected from real people. Do not describe them as actual survey findings. Replace them with consent-based, anonymised survey responses before making claims about a real population.

## Live website
After GitHub Pages deployment, the site should be available at:
https://goldenmalik5645-create.github.io/social-media-analytics/

## Project contents
- `index.html` — responsive dashboard with interactive purpose filter and charts.
- `data/sample_survey.csv` — synthetic example records for analysis practice.
- `analysis.py` — Python script for summary statistics and charts.
- `PROJECT_REPORT.md` — project report draft, methodology and limitations.
- `questionnaire.md` — sample questionnaire for an approved, voluntary survey.

## Run locally
Open `index.html` in a browser. For Python analysis, install packages:
```bash
python -m pip install pandas matplotlib
python analysis.py
```
The Python script reads `data/sample_survey.csv` relative to its own folder and saves charts in `output/`.

## Publish with GitHub Pages
The repository includes a GitHub Actions workflow. In GitHub, open **Settings → Pages** and select **GitHub Actions** as the build and deployment source if it is not already selected. Then open **Actions** and check the Pages workflow. The first deployment can take a few minutes.

## Ethical notes
Survey participation should be voluntary and anonymous. Do not collect names, phone numbers, email addresses, passwords, exact addresses, or other identifying details. Since some respondents may be minors, obtain project-guide approval and appropriate parent/guardian permission before surveying them.