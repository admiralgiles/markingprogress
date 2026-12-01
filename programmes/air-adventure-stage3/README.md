# Air Adventure Skills – Stage 3 Challenge

Activity programme pack for the 142nd Dublin (Esker) Scout Group. Three patrols, six teams, six stations, 75 minutes.

## What is in here

- `src/pack1/` Programme management: overview and briefing, equipment and printing, staffing, rotation schedule, scoreboard, competency mapping.
- `src/pack2/` Scout materials: station instruction cards, individual challenge sheets, team answer sheets, message cards, team rotation cards, and the table-tent station signs (`station-signs.html`).
- `src/pack3/` Scouter only: marking guides, quizmaster booklet, quiz answer key, Flight Challenge scoring sheet.
- `diagrams/` The SVG diagrams. `make_diagrams.py` writes them, so change the drawing code there and re-run it.
- `config/patrol-names.txt` The patrol names. Change these, then rebuild.
- `output/` The built PDFs and Word files, one of each per document (the tent signs and the A3 diagram are PDF only).

## Replacing the patrol names

Edit `config/patrol-names.txt`:

```
PATROL_A=Your first patrol name
PATROL_B=Your second patrol name
PATROL_C=Your third patrol name
```

## Building

Needs `pandoc` and Google Chrome (or Chromium) on the machine.

```bash
python3 build.py
```

The build writes the PDFs and Word files into `output/`.

## Before you use it

The Stage 3 competency mapping (`src/pack1/06-competency-mapping.md`) is provisional. The official Scouting Ireland documents could not be opened when it was written. Check the items against the current logbook before you claim any requirement is met.
