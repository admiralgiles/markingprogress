# Pack 1: Master rotation schedule

Patrol names: see `config/patrol-names.txt`. The default names are used here. Replace them before printing.

---

## Team identifiers

| Team code | Patrol | Team |
|---|---|---|
| A1 | {{PATROL_A}} | Team 1 |
| A2 | {{PATROL_A}} | Team 2 |
| B1 | {{PATROL_B}} | Team 1 |
| B2 | {{PATROL_B}} | Team 2 |
| C1 | {{PATROL_C}} | Team 1 |
| C2 | {{PATROL_C}} | Team 2 |

---

## How to read this

- Each row is a round. Each round is 10 minutes.
- Each column is a team.
- The number in the box is the station that team is at.
- Stations are numbered 1 to 6 clockwise around the hall.
- Each team moves to the next station number at every changeover. From Station 6 they go back to Station 1.

---

## Master schedule

| Round | Time | A1 | A2 | B1 | B2 | C1 | C2 |
|---|---|---|---|---|---|---|---|
| 1 | 0:05 to 0:15 | Station 1 | Station 2 | Station 3 | Station 4 | Station 5 | Station 6 |
| 2 | 0:16 to 0:26 | Station 2 | Station 3 | Station 4 | Station 5 | Station 6 | Station 1 |
| 3 | 0:27 to 0:37 | Station 3 | Station 4 | Station 5 | Station 6 | Station 1 | Station 2 |
| 4 | 0:38 to 0:48 | Station 4 | Station 5 | Station 6 | Station 1 | Station 2 | Station 3 |
| 5 | 0:49 to 0:59 | Station 5 | Station 6 | Station 1 | Station 2 | Station 3 | Station 4 |
| 6 | 1:00 to 1:10 | Station 6 | Station 1 | Station 2 | Station 3 | Station 4 | Station 5 |

---

## Check: every team at every station once

Each row shows one round. Each column shows one team. Read each column top to bottom.

| Team | Stations visited in order | All six, once each? |
|---|---|---|
| A1 | 1, 2, 3, 4, 5, 6 | Yes |
| A2 | 2, 3, 4, 5, 6, 1 | Yes |
| B1 | 3, 4, 5, 6, 1, 2 | Yes |
| B2 | 4, 5, 6, 1, 2, 3 | Yes |
| C1 | 5, 6, 1, 2, 3, 4 | Yes |
| C2 | 6, 1, 2, 3, 4, 5 | Yes |

## Check: no two teams at the same station in a round

| Round | Stations in use | Teams at each station |
|---|---|---|
| 1 | 1, 2, 3, 4, 5, 6 | One team each |
| 2 | 1, 2, 3, 4, 5, 6 | One team each |
| 3 | 1, 2, 3, 4, 5, 6 | One team each |
| 4 | 1, 2, 3, 4, 5, 6 | One team each |
| 5 | 1, 2, 3, 4, 5, 6 | One team each |
| 6 | 1, 2, 3, 4, 5, 6 | One team each |

## Movement direction

Every team moves from station N to station N+1 (or from 6 to 1). That is clockwise, as long as the stations are numbered clockwise round the hall.

---

## Who is at each station in each round

| Station | Round 1 | Round 2 | Round 3 | Round 4 | Round 5 | Round 6 |
|---|---|---|---|---|---|---|
| 1 | A1 | C2 | C1 | B2 | B1 | A2 |
| 2 | A2 | A1 | C2 | C1 | B2 | B1 |
| 3 | B1 | A2 | A1 | C2 | C1 | B2 |
| 4 | B2 | B1 | A2 | A1 | C2 | C1 |
| 5 | C1 | B2 | B1 | A2 | A1 | C2 |
| 6 | C2 | C1 | B2 | B1 | A2 | A1 |

Read across a row to see which team is at a station in each round. Each station has one team in every round, and each team appears once in every row of the master schedule above.

---

## Changing the patrol names

Edit `config/patrol-names.txt` in the programme folder. Each line is:

```
PATROL_A=Your first patrol name
PATROL_B=Your second patrol name
PATROL_C=Your third patrol name
```

Then run the build again. The names replace {{PATROL_A}}, {{PATROL_B}} and {{PATROL_C}} in every document.
