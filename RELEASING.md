# Publishing to GitHub and Zenodo

## Review the prepared release

- Review the diff, v05 deletions, v06 notebook, and supplied results before committing.
- Confirm the collective author in `CITATION.cff` and copyright holder in `LICENSE`;
  replace with approved contributor names if appropriate.
- Install requirements in a fresh environment and complete a full study run.
  Keep the executed notebook and ZIP from that same run together. Do not describe
  the runner/dependency additions as scientifically verified until that run passes.
- Inspect notebook outputs for local paths or information unsuitable for publication.
- Raw UCI downloads are ignored; retain `data/README.md`. Git ignore rules do not
  untrack files that were committed earlier; check `git ls-files data`.
- The supplied result tables and PDFs should be committed along with the notebook.
  Attach a matching results ZIP to the release if desired.

## Push the reviewed files

The configured remote is `https://github.com/dheeraj-ue/team-oversight-credit-review`.
From the repository directory:

```sh
git status --short
git diff --check
git add README.md LICENSE .gitignore .gitattributes requirements.txt run_study.py CITATION.cff CHANGELOG.md CONTRIBUTING.md RELEASING.md data/README.md
git add team-oversight-fair-calibrated-credit-v06.ipynb fairness_review_capacity_results_v06
```

Review and explicitly stage removal of the absent v05 notebook and old ZIP if that
replacement is intended. Inspect `git diff --cached --stat` and `git diff --cached`
before committing and pushing your current branch. These commands have not been
run on your behalf.

## Create the Zenodo link

1. Sign in at https://zenodo.org/ using GitHub and authorize repository access.
2. In Zenodo's GitHub integration, enable this repository **before** creating the
   release. If it is missing, check GitHub application access and visibility.
3. Confirm citation authors and release metadata, then publish GitHub release
   `v0.6.0` from the reviewed commit. Prepare a draft first if needed.
4. Check the resulting Zenodo record, archived files, authors, version and license.
   If automatic archiving fails, inspect the integration error before retrying.
5. Copy the actual version DOI and DOI badge from Zenodo. Add the DOI to
   `CITATION.cff`, add the badge/link to README, and record the actual release date.
   A concept DOI identifies all versions; the version DOI identifies this release.
   Metadata changes after archiving belong in a subsequent release or a Zenodo
   metadata edit; they do not change the already archived GitHub snapshot.

No DOI or deposit is reserved by these local files. Publishing requires access to
your GitHub and Zenodo accounts. Official guidance:
https://help.zenodo.org/docs/github/ and https://zenodo.org/account/settings/github/.
