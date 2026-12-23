# qscore

Scoring library behind Quera's contest scoreboards, plus the three small services that use it.

```bash
pip install -r requirements-dev.txt
QSCORE_BACKEND=json pytest -q      # backends: json, sqlite (sqlite needs Python 3.13+)
bash services/grader/build.sh      # every service has its own build script
```

Python 3.15 support is in progress: one test is known to fail on 3.15 release candidates.

CI workflow is now enabled for the qscore project.
