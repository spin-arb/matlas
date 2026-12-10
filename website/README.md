# Publication

Transferred Zensical staging, assets and gh-pages deployment from the pinned infrastructure donor. Run `uv run --no-project --with zensical==0.0.71 python website/build.py`, then `python3 website/tests/check_site.py`. Schema validation is part of the build. Increment publish.txt on every site-changing merge. No source content is deployed.
