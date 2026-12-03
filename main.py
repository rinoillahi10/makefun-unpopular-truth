#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth.

Candidates (scored 1-5 on each judge criterion: honesty/unpopular,
rings-true, half-known-but-unadmitted, tight/memorable, fresh):

1. "Most meetings exist so nobody has to admit the decision was already
   made in a group chat."
   [5,5,4,4,4] = 22 -- strong, but "group chat" dates it slightly.
2. "Nobody reads the terms and conditions; we all just click agree and
   hope the fine print never finds us."
   [4,5,4,3,3] = 19 -- true but two clauses, a bit long, recycled topic.
3. "The quick call is never quick, and everyone who schedules one knows it."
   [4,5,5,4,3] = 21 -- good, but "quick call" is a well-worn gripe.
4. "Your phone isn't the distraction; it's where you go to avoid the thing
   you already know you should be doing."
   [5,5,5,4,4] = 23 -- honest, universal, admits avoidance. Slightly long.
5. "Nobody is too busy; you're just ranked below everything else that day."
   [5,5,5,5,4] = 24 -- brutal, instantly recognisable, tight, repeatable.
   Second-person "you" stings harder: the reader feels it about themselves,
   which is exactly criterion (2). Final pick, tightened from the
   third-person draft ("they just rank you") to the direct form.
6. "Most of us aren't waiting for the right time, we're waiting for
   permission to want what we already want."
   [4,4,4,3,3] = 18 -- soft, reads like advice/platitude.

Winner: candidate 5. It is the most brutally honest, most repeatable,
and the line a judge would actually repeat to a friend the next day.
"""

import os

ENTRY = "Nobody is too busy; you're just ranked below everything else that day."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
