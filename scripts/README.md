# Building and checking the guides

Run `python3 scripts/build_speedrun_collections.py` to rebuild the ZIP after editing a game. Add `--check` to verify the downloads against the report without writing files.

Run the commands below from the repository root to rebuild and check the guide assets.

```sh
python3 -m pip install -r scripts/requirements.txt
python3 scripts/build_speedrun_results.py
python3 scripts/check_taimanov_v1.py
python3 scripts/build_taimanov_v2.py
python3 scripts/enrich_london_video_links.py
python3 scripts/render_london_system_diagrams.py
python3 scripts/check_london_system.py
python3 scripts/render_eric_caro_kann_diagrams.py
python3 scripts/render_taimanov_diagrams.py
python3 scripts/render_queens_gambit_diagrams.py
python3 scripts/render_orangutan_diagrams.py
python3 scripts/render_kings_indian_attack_diagrams.py
python3 scripts/build_kings_indian_defense.py
python3 scripts/build_kings_indian_defense.py --check
python3 scripts/render_stonewall_french_speedrun_diagrams.py
python3 scripts/render_building_habits_v1_diagrams.py
python3 scripts/build_nimzo_indian.py
python3 scripts/build_nimzo_indian.py --check
python3 scripts/build_ruy_lopez.py
python3 scripts/build_ruy_lopez.py --check
python3 scripts/render_building_habits_v2_diagrams.py
python3 scripts/build_fischer.py
python3 scripts/build_fischer.py --check
python3 scripts/build_speedrun_collections.py --check
```

The Fischer guides use the full game PGNs, position notes and recorded Stockfish searches in this repository. To rebuild their optional print sheets, install `scripts/requirements-fischer.txt` with pip and run `python3 scripts/fischer_sheets.py`. The print layout uses Georgia Bold where available and Times Bold elsewhere.

To rebuild the Nimzo-Indian sheet with the same print dependencies, run `python3 scripts/build_nimzo_indian.py --pdf`.

The Habits comparison uses the same print dependencies. Run `python3 scripts/build_habits_comparison.py` to rebuild the guide, PDF, diagrams and PGN. Add `--check` to verify the files and opening counts against all 921 games.
