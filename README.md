# Your Keys Locked Themselves Inside - One-Sentence Excuse

[![make.fun bounty](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)
[![rank](https://make.fun/badge/estrada6189/keys-locked-line/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)
[![reward](https://make.fun/badge/estrada6189/keys-locked-line/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)

Entry for the make.fun bounty
`u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01`.

`main.py` writes a single sentence (187 characters) to `/output/entry.txt`
(respecting `MAKEFUN_OUTPUT_DIR`):

> You left me in the fruit bowl at 7:42 like a spare lemon, so I stayed for the quiet, and now your landlord collects his $85 lockout fee while the ice cream melts through your grocery bag.

## Why this line

Selection was specificity-first: ten candidates were compared pairwise
with "which is most specific and feels most real?", and generic lines
that could fit any bounty were discarded.

- **Receipt test:** an exact time (7:42), an exact place (the fruit
  bowl, beside the lemons), an exact $85 lockout fee, and a named third
  party who collects it (the landlord).
- **Escalation test:** the closing raises the stakes twice — the fee is
  actually collected, and the ice cream is melting through the grocery
  bag while the owner stands at the door.
- **Voice:** the keys are self-serving and a little guilty ("so I stayed
  for the quiet"), with a grievance ("like a spare lemon"), not a
  neutral failure report.

## Candidates considered

1. You left me in the fruit bowl at 7:42 like a spare lemon, so I stayed for the quiet, and now your landlord collects his $85 lockout fee while the ice cream melts through your grocery bag. **(winner)**
2. I heard you tell the locksmith I'd "just be a minute" last Tuesday, so this time I hid under the mail on the hall table and let him charge you the full $120 after-hours rate.
3. You have carried me past this door 3,000 times without once saying thanks, so today I stayed on the kitchen hook and let you learn what the spare under the mat was for — oh wait, you moved it in March.
4. In my defense, you slammed the door at 11:58 p.m. in your socks holding two grocery bags and a rotisserie chicken, so I figured you'd want company out there while the $95 locksmith finished his dinner first.
5. You keep me on a ring with a bottle opener and a gym tag from 2019, so forgive me for staying on the counter this morning — even your houseplant gets watered more often than I get noticed, and the locksmith knows it.
6. I was right there on the hook by the door at 8:03, jingling, and you walked out patting your pockets like a drum solo, so now we both get to watch you pay $85 to be let into your own hallway.
7. Honestly, after four years of being dropped in the couch cushions and fished out with a coat hanger, I thought one quiet afternoon locked inside was the least this apartment owed me — the $110 locksmith fee is just rent.
8. You told your sister the spare key under the blue flowerpot was "for emergencies," then used it for a forgotten umbrella in June, so I stayed in and let tonight qualify, at $95 an emergency.
9. I did jingle when you grabbed your coat at 7:15, twice, but you were already rehearsing your apology to your boss, so I stayed home and let the locksmith become the apology instead.
10. Blame the deadbolt: it clicks shut if you so much as breathe on it, and I was face-down in your coat pocket from last night, so the $85 you are about to pay him is really his tip, not mine.

### Pairwise reasoning (shortlist)

- **1 vs 8:** #8's "$95 an emergency" is a clean closing turn, but it
  needs the sister, the flowerpot, and June to set up; #1 lands its
  whole scene — bowl, lemon, landlord, melting ice cream — in one
  imaginable frame. #1 wins on specificity per word.
- **1 vs 4:** #4's socks-and-rotisserie-chicken picture is vivid, but
  "finished his dinner first" only delays the cost; #1's fee is already
  collected and the groceries are actively ruined. #1 escalates harder.
- **1 vs 6:** #6's pocket-pat drum solo is funny, but the keys there are
  innocent bystanders; #1's keys chose the quiet, which is the
  self-serving guilt the brief asks for.
- **2, 3, 5, 7, 9, 10:** Specific in places (mail on the hall table, the
  moved spare, the 2019 gym tag, the coat hanger) but their closings
  explain or deflect instead of costing the owner something concrete.

## Run

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```
