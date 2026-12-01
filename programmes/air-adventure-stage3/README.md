# Air Adventure Skills Stage 3 Challenge: master pack

One print-ready PDF (22 pages) and one editable Word file.

- `output/Air-Adventure-Stage3-Pack.pdf` the pack to print
- `output/Air-Adventure-Stage3-Pack.docx` editable copy (the tabletop signs are plain text in the Word file, because they fold)
- `src/pack.html` the content, one page per `<section>`
- `diagrams/` the SVG pictures, and `make_diagrams.py` that draws them
- `config/patrol-names.txt` the patrol names
- `build.py` builds both files

## Changing the patrol names

Edit `config/patrol-names.txt`, then run:

```bash
python3 build.py
```

## Building

Needs `pandoc` and Google Chrome (or Chromium).

## Pages

| Pages | Who for | What |
|---|---|---|
| 1 to 2 | Scouters only | Programme, briefing, jobs, equipment, printing checklist, safety, rotation |
| 3 to 8 | Scouts | Six tabletop station signs (print once each) |
| 9 | Scouts | Station 1 team sheet (print 6) |
| 10 | Scouts | Station 2 message cards (print once, cut in half) |
| 11 | Scouts | Station 2 recording sheet (print 6, cut in half) |
| 12 to 13 | Scouts | Station 3 team sheet (print 6, double-sided) |
| 14 to 15 | Scouts | Station 4 team sheet (print 6, double-sided) |
| 16 | Scouts | Station 5 answer sheet (print 6) |
| 17 | Scouts | Station 6 instructions and target (print once) |
| 18 | Scouters only | Station 6 scoring sheet, all six teams |
| 19 | Scouters only | Quizmaster sheet with answers |
| 20 | Scouters only | Marking guide, Stations 1 to 4 |
| 21 | Scouters only | Master scoreboard |
| 22 | Scouters only | Competency mapping (provisional) |

## Before you use it

The Stage 3 competency mapping (page 22) is provisional. The official Scouting Ireland documents could not be opened when it was written. Check the items against the current logbook before you record any requirement as met.
