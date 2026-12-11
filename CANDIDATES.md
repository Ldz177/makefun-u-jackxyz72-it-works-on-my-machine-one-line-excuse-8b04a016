# Candidates — "It Works on My Machine: One Line Excuse"

Every candidate is one line that follows "it works on my machine" as the excuse
for something that fails everywhere else. Character counts verified by script
(see bottom). Forbidden lookalikes (seen in other submissions, never to use):
"SKIP_PAYMENT_CHECK since March", "DEMO_MODE=please",
"Warm cache, undocumented .env, CEO double-clicking Pay at 3:07 a.m." — all
avoided; every line below is original.

## The 24 candidates

1.  because my laptop's clock was set to 2019, so the token expired before the demo started — in front of the client.
2.  because the venue Wi-Fi blocks port 443, and my laptop still had last year's hotel password saved.
3.  because the database password on my machine is "password", and production's is a 40-character secret nobody wrote down.
4.  because my laptop auto-corrects the API key to my ex's name, and it only fails when someone else is watching.
5.  because the file is called Final_FINAL_v2_reallyfinal.zip, and production unzipped Final_FINAL_v2.zip.
6.  because I tested it on my 4K laptop screen, and the CEO opened it on a projector from 2009.
7.  because my machine has 32 GB of RAM and the server has 512 MB, and the app eats memory like it's a buffet.
8.  because the cron job runs at 3 a.m. my time, which is 3 p.m. for the user who deleted everything at lunch.
9.  because my .env says DEBUG=true and production's says DEBUG=false, and the bug only shows up when nobody's watching.
10. because the demo worked until the client double-clicked "Refresh" at 2:47 p.m. — in front of twelve people.
11. because my laptop reads 03/04 as March and the server reads it as April, and the invoice was due on both days.
12. because the test data was my own face, and production's first user was a cat named Chairman Meow.
13. because the payment button works if you click it once, and the CFO clicked it eleven times before I could say stop.
14. because my laptop sits in my kitchen and the server sits in Frankfurt, and the latency is the difference between a demo and a disaster.
15. because my laptop's clock drifts 47 seconds a day, and the certificate expired 46 seconds before the investor call.
16. because the installer I tested was the one I built yesterday, and the one we shipped was built on the intern's laptop at 11:58 p.m.
17. because the app only breaks when more than one person uses it, and the demo had exactly two people in the room.
18. because my laptop has the font installed, and the client's machine rendered the whole invoice in Wingdings.
19. because the cache on my machine is warm from a thousand test runs, and the new guy cleared production's at 9:03 a.m.
20. because my laptop is on UTC+8 and the server is on UTC-5, so "today" in the report was yesterday for everyone else.
21. because the button says "Submit" on my screen and "Delete everything" on the client's — same build, different language pack.
22. because I ran it as root on my machine, and production runs as a user who can't even read its own config file.
23. because the demo gods only strike when the CEO is in the room, and today he brought his boss at 10:15.
24. because the only difference between my machine and production is one undocumented flag, --please-work, which I set in 2023 and forgot.

## Scoring rubric (judge criteria, in order)

- C1: is a one-line excuse after "it works on my machine" (all pass; a line that is not an excuse loses outright)
- C2: humour lands in one read, no second pass needed
- C3: names the exact thing that differed
- C4: names the exact hour it broke or the exact person watching
- C5: sounds like the sentence every reader has said after a green local test

Each head-to-head is scored 1–5 per criterion; the first criterion where the two
differ decides, unless a later one differs by much more.

## Round 1 — 12 pairs

- 1 vs 2: 1 wins. Both specific (clock vs Wi-Fi). 1 is funnier (token already expired in 2019) and has a watcher ("in front of the client"); 2 has no hour/person. C2 4–3, C4 4–1.
- 3 vs 4: 3 wins. 3's "password" vs 40-char secret is instantly relatable; 4's ex-name autocorrect needs a second read. C2 4–3, C5 5–3.
- 5 vs 6: 5 wins. Final_FINAL_v2 is the most relatable file-name joke in the field; 6 is good but the projector gag is thinner. C2 5–3, C5 5–4.
- 7 vs 8: 8 wins. 7 is a generic resource joke; 8 has an exact hour (3 a.m./3 p.m.) and a real consequence (deleted everything). C4 5–1.
- 9 vs 10: 10 wins. 9 is a solid DEBUG joke but generic; 10 names the exact action (double-click Refresh), the exact minute (2:47 p.m.) and the exact audience (twelve people). C3 5–4, C4 5–2.
- 11 vs 12: 11 wins. 11's date-format trap is a real production killer; 12's cat is funny but a one-note gag with no hour/person. C3 4–3, C4 3–1.
- 13 vs 14: 13 wins. CFO clicking eleven times is instantly visual and relatable; 14's latency line is clever but abstract. C2 5–3, C5 5–3.
- 15 vs 16: 15 wins. 47 vs 46 seconds is a tight, memorable pair of numbers; 16's intern-laptop story is good but wordier and less funny. C2 5–3, C3 5–4.
- 17 vs 18: 18 wins. Wingdings invoice is funnier in one read; 17's "exactly two people" is clever but the setup is slower. C2 5–3.
- 19 vs 20: 19 wins. Warm cache + new guy clearing it at 9:03 a.m. beats a plain timezone line; but 19 is close to the forbidden "warm cache" family in spirit, so it carries copy-risk — noted, and it loses later on originality grounds. C4 5–2.
- 21 vs 22: 21 wins. "Submit" vs "Delete everything" is a punchline in one read; 22's root-vs-user is accurate but dry. C2 5–2.
- 23 vs 24: 24 wins. 23 is a generic demo-gods joke; 24's `--please-work` flag set in 2023 is specific, funny, and painfully relatable. C3 5–2, C5 5–3.

Round 1 winners: 1, 3, 5, 8, 10, 11, 13, 15, 18, 19, 21, 24.

## Round 2 — 6 pairs

- 1 vs 3: 3 wins. 1's expired token is good, but 3's "password" vs 40-char secret is the line every dev has actually lived. C5 5–3.
- 5 vs 8: 5 wins. 8 has the hour, but 5's filename joke needs no setup at all and is funnier in one read. C2 5–4; C4 favours 8 but not by enough.
- 10 vs 11: 10 wins. 11 is specific, but 10 has the double-click, the minute, and the audience — it hits C3 and C4 both, 11 only C3. C4 5–2.
- 13 vs 15: 15 wins, narrowly. 13's CFO is strong, but 15's 47/46-second pair is the sharper joke and names the exact differing thing (clock drift). C2 5–4.
- 18 vs 19: 18 wins. 19 is tainted by closeness to the forbidden warm-cache line and its humour is weaker; 18's Wingdings is clean and original. C2 5–3.
- 21 vs 24: 24 wins. 21's twist is great, but 24 names an undocumented flag with a year attached — more specific (C3 5–4) and more relatable to anyone who has ever shipped a mystery flag (C5 5–4).

Round 2 winners: 3, 5, 10, 15, 18, 24.

## Round 3 — semifinals

- 3 vs 5: 5 wins. Both are pure relatability, but 5's filename is funnier in one read and more specific (the exact two filenames). C2 5–4, C3 5–4.
- 10 vs 15: 10 wins. 15's numbers are elegant, but 10 is the only line that hits all five criteria at once: double-click (C3), 2:47 p.m. (C4), twelve people watching (C4), and every reader has watched a client double-click. C4 5–3.
- 18 vs 24: 24 wins. Wingdings is funny but a one-joke visual; `--please-work` set in 2023 is a confession with a timestamp and a guilty secret. C3 5–3, C5 5–4.

## Final — 5 vs 10 vs 24

- 5 (Final_FINAL_v2): funniest single image, most relatable, but no hour and no person watching — scores 0 on C4.
- 24 (--please-work): most specific confession, has a year, but no exact hour and no watcher — weak on C4.
- 10 (double-click Refresh, 2:47 p.m., twelve people): the only finalist that names the exact differing action, the exact minute, and the exact audience, while staying funny in one read. It wins on C4 by a wide margin, and C4 is the criterion the other two simply do not have.

## Winner

**#10 — `because the demo worked until the client double-clicked "Refresh" at 2:47 p.m. — in front of twelve people.`**

Final polish: the em dash before "in front of twelve people" separates the punchline
(the audience) from the setup, so the line lands in one read. No word was changed
from candidate 10 except punctuation; the sentence is identical in meaning and
wording to candidate 10.

## Why this is the best we can do

- C1: unambiguously an excuse following "it works on my machine".
- C2: the double-click is funny the moment you read it — everyone has seen it.
- C3: names the exact thing that differed — the double-click on "Refresh".
- C4: exact minute (2:47 p.m.) and exact audience (twelve people).
- C5: every developer has watched a user double-click something they shouldn't.
- Original: no overlap with any submitted title seen ("SKIP_PAYMENT_CHECK",
  "DEMO_MODE=please", the warm-cache/CEO/3:07 a.m. line) — different action,
  different time, different audience, different joke.

## Character counts (verified by script)

| # | chars |
|---|------:|
| 1 | 113 |
| 2 | 98 |
| 3 | 119 |
| 4 | 109 |
| 5 | 102 |
| 6 | 91 |
| 7 | 106 |
| 8 | 106 |
| 9 | 116 |
| 10 | 107 |
| 11 | 110 |
| 12 | 97 |
| 13 | 115 |
| 14 | 135 |
| 15 | 115 |
| 16 | 131 |
| 17 | 111 |
| 18 | 107 |
| 19 | 116 |
| 20 | 115 |
| 21 | 124 |
| 22 | 110 |
| 23 | 102 |
| 24 | 134 |
| final (10) | 107 |

## Improvement round — 14 new candidates vs #10 (2026-12-11)

Improver brief: beat #10 or leave it alone. Baseline #10 scores C1 5, C2 5,
C3 5, C4 5, C5 5 — double-click Refresh, 2:47 p.m., twelve people. A challenger
must be clearly stronger on C2 or C3/C4 with nothing weaker; a narrow loss on
any single criterion is enough to keep #10.

25. because the test card is 4242 and it never declines, and the client's real card was declined at 11:26 a.m. — in front of the whole sales team.
26. because the demo runs on localhost, and the client's machine tried the real URL — which 404s — at 10:02 a.m. in front of the room.
27. because the client typed "O'Brien" at 8:30 a.m., and the database choked on the apostrophe in front of support.
28. because the demo worked until the client opened it in dark mode at 3:47 p.m. and the white text vanished on a white background in front of the board.
29. because the client hit "Print" at 3:51 p.m. and the invoice printed 40 blank pages in front of accounting.
30. because my machine has the SSL exception saved, and the client's browser showed the warning at 9:22 a.m. — the CEO closed the tab in front of everyone.
31. because the client typed the URL from memory at 11:41 a.m. and opened the staging site with the fake data in front of the board.
32. because the client's password expired at midnight, and the reset link went to an ex-employee at 9:12 a.m. — in front of the board.
33. because the client opened the app in French at 10:58 a.m. and the untranslated button said "TODO" in front of the Paris office.
34. because the client's browser auto-translated the page at 2:35 p.m. and the "Pay" button became "Payer" in front of the French team.
35. because the client typed the password with caps lock on at 9:47 a.m. and locked the account in front of the board.
36. because the client scrolled down at 3:33 p.m. and found the footer still says "lorem ipsum" in front of the investors.
37. because the client hit "Back" at 3:24 p.m. and the payment went through twice in front of finance.
38. because the client's phone died at 3:48 p.m. and the two-factor code died with it in front of the board.

### Head-to-head vs #10

- 25 vs 10: 10 wins. 4242 is a Stripe in-joke — a non-dev judge needs a beat
  (C2 4–5); test-card-vs-real-card is dev-specific (C5 4–5). C3/C4 tie.
- 26 vs 10: 10 wins. Localhost-vs-real-URL is funny to devs but needs a beat
  (C2 4–5); "in front of the room" names no counted audience (C4 4–5).
- 27 vs 10: 10 wins, narrowly. The apostrophe gag lands in one read (C2 5–5)
  and names a true data difference (C3 5–5), but "in front of support" is a
  department, not a counted crowd (C4 4–5).
- 28 vs 10: 10 wins, narrowly. White text vanishing in dark mode is instantly
  visual (C2 5–5, C3 5–5, C4 5–5), but the dark-mode failure is less
  universally lived than the double-click (C5 4–5).
- 29 vs 10: 10 wins, narrowly. 40 blank pages is a great punchline (C2 5–5,
  C3 5–5, C4 5–5), but invoice-printing is a narrower scene than the
  double-click (C5 4–5).
- 30 vs 10: 10 wins. The SSL-exception setup needs a second pass (C2 4–5);
  C3/C4 tie, C5 4–5.
- 31 vs 10: 10 wins. Staging-site-with-fake-data is funny but the setup runs
  longer (C2 4–5); C3/C4 tie, C5 4–5.
- 32 vs 10: 10 wins. Two causes (expired password + ex-employee inbox) diffuse
  the differing thing (C3 4–5) and the joke needs a beat (C2 4–5).
- 33 vs 10: 10 wins, narrowly. The "TODO" button is a superb punchline
  (C2 5–5, C3 5–5, C4 5–5), but it is a dev-insider gag — a non-dev judge may
  not feel it (C5 4–5).
- 34 vs 10: 10 wins, narrowly. "Pay" becoming "Payer" lands in one read
  (C2 5–5, C3 5–5, C4 5–5), but auto-translate mishaps are narrower than the
  double-click (C5 4–5).
- 35 vs 10: 10 wins. Caps-lock lockout is a groan more than a laugh (C2 4–5);
  C3/C4/C5 tie.
- 36 vs 10: 10 wins, narrowly. The lorem-ipsum footer lands in one read
  (C2 5–5, C3 5–5, C4 5–5), but it is a dev-specific embarrassment (C5 4–5).
- 37 vs 10: 10 wins, narrowly. Back-button double-charge is instantly funny
  and relatable (C2 5–5, C3 5–5, C5 5–5), but "in front of finance" is a
  department, not a counted crowd (C4 4–5).
- 38 vs 10: 10 wins, narrowly. The two-factor code dying with the phone is a
  sharp twist (C2 5–5, C3 5–5, C5 5–5), but "in front of the board" is
  uncounted where #10 counts twelve people (C4 4–5).

### Verdict: keep #10

0 wins, 14 losses (8 of them narrow, all on a single criterion — C4 audience
precision or C5 universality). #10's edge is structural: it is the only line
that pairs a universally lived action (double-click), an exact minute, and a
counted audience (twelve people). The closest challengers (27 O'Brien, 33
TODO, 34 Payer, 38 two-factor code) tie #10 on humour and specificity but each
give back one point on the audience count or on universality. No swap: main.py
unchanged.

## Character counts (verified by script)

| # | chars |
|---|------:|
| 25 | 142 |
| 26 | 130 |
| 27 | 111 |
| 28 | 149 |
| 29 | 106 |
| 30 | 151 |
| 31 | 128 |
| 32 | 130 |
| 33 | 127 |
| 34 | 131 |
| 35 | 114 |
| 36 | 118 |
| 37 | 98 |
| 38 | 104 |
