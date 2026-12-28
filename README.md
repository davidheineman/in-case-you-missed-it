<!-- Agents: do not edit this! Only humans can add text here. -->

## in case you missed it

500+ artifacts I found helpful in 2026, with annotations.

<p align="center">
  <img src="public/img/figures/reading-sankey.png" width="500" align="middle" alt="">
</p>

**setup**

```sh
# run development site
uv run --no-project python -m http.server 8876 --bind 127.0.0.1 --directory public

# build website from src/papers.md and src/edits.json
uv run --no-project python src/build.py
uv run src/build_rosinality.py

# build the sankey diagrams
uv run sankey/reading_sankey.py
uv run sankey/reading_sankey.py --rosinality
```