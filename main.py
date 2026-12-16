"""One-Liner Laughs: A Beginner's Joke Bounty entry.

Gate (from RULES.txt): /output/entry.txt must be UTF-8 text of
1 to 200 characters, not only white space. Judge: first on-theme
(single short funny sentence, light humour), then twist/surprise,
clear quick punchline, economy, freshness/relatability.

Candidates generated (18-20, distinct, specific; generic loses):
 1. I told my plant I needed space, so now it leans toward the
    window like it's also avoiding this conversation.
 2. My calendar said 'free afternoon,' so I scheduled a nap, a
    snack, and absolutely no personal growth.
 3. I bought a planner to get organized, and now I lose it in a
    much more structured way.
 4. My houseplant isn't dead, it's just committed to a very
    convincing impression of autumn.
 5. I put my phone on silent and spent ten minutes checking if
    silence was working.
 6. Sorry I'm late, my GPS said 'recalculating' with such
    confidence I assumed it had a better life plan.
 7. I joined a gym for the energy, and now I'm too tired from
    telling people I joined a gym.
 8. My fridge light sees me at 3 a.m. so often we've stopped
    pretending this is about water.
 9. I tried to be spontaneous, but I needed three days to plan
    how spontaneous I'd be.
10. I asked my cat for emotional support and she sat on the
    exact book I was trying to read.
11. My alarm and I have a toxic relationship: it wakes me up,
    I snooze it, and we both pretend tomorrow will be different.
12. I watered my fake plant for a month before realizing it was
    thriving on my confidence alone.
13. Sorry I missed your call, I was watching it ring while
    rehearsing a casual 'hey' in three different tones.
14. I bought noise-canceling headphones to focus, and now I can
    hear my own thoughts in surround sound.
15. My to-do list has 'make a to-do list' on it, so technically
    I'm already behind schedule.
16. I told my suitcase we were traveling light, and it
    immediately gained twelve pounds of 'just in case.'
17. I set five alarms to wake up early and slept through them
    like a professional snooze athlete with sponsorships.
18. My mirror and I agreed to be honest, then it immediately
    showed me my hair before coffee.
19. I tried meal prep Sunday and by Wednesday I was eating the
    same chicken like it owed me rent.
20. I put a 'do not disturb' sign on my door, and my cat took
    it as a personal invitation to sing.

Internal pairwise tournament (specificity / surprise / fit):
- R16: 12>1 (twist lands in last words, no explanation tail),
  3>2 (structured losing is a sharper turn than no-growth),
  5>4 (checking silence is actable; autumn is a soft image),
  13>6 (rehearsing 'hey' is painfully specific; GPS is stock),
  8>7 (fridge complicity beats gym-tired, a known shape),
  9>10 (spontaneity paradox quicker than cat-on-book),
  16>11 (suitcase weight visual; alarm relationship is stock),
  14>15 (surround-sound thoughts fresher than list-on-list),
  19>17 (chicken owing rent specific; snooze athlete padded),
  20>18 (cat singing invitation; mirror hair is generic).
- QF: 12>5 (confidence-alone twist bigger than silence check),
  3>9 (planner paradox concrete; spontaneous-plan is familiar),
  13>8 (three tones of 'hey' more specific than fridge light),
  16>14 (twelve pounds of 'just in case' is a concrete image),
  19>20 (rent-owing chicken beats cat, a crowded joke animal).
- SF: 12>3 (both self-owning, but fake plant has a reveal and
  a final-word punch; planner needs 'structured' to do work),
  13>16 (missed-call excuse is instantly relatable; suitcase
  needs the packing context), 12>19 (cleaner, faster aloud).
- Final: 12>13. The missed call is relatable but the laugh is
  spread across the rehearsal detail; the fake plant withholds
  'fake' as the turn and ends on the absurd cause, so the laugh
  arrives in one beat on first read. Winner: candidate 12.

Revision log:
- v1: candidate 12 verbatim (92 chars). 'before realizing it
  was thriving on my confidence alone' explains after the turn;
  judge rewards economy and a punchline that ends the line.
- v2: cut the explanation tail, add 'proudly' for character,
  semicolon so the absurd cause is the final beat: 'I proudly
  watered my fake plant for a month; it thrived entirely on
  my confidence.' Faster aloud, punchline last.
- v3: read aloud, 'entirely on my confidence' trails off;
  'on my confidence alone' puts the stress on the final word
  'alone', mirroring the proud-but-pointless watering. Final
  line below; single sentence, well under the 200-char gate.
"""

LINE = (
    "I proudly watered my fake plant for a month; "
    "it thrived on my confidence alone."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip() == LINE and LINE.strip()
    assert "\n" not in LINE
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
