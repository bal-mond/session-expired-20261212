"""One-line expired-session notice: funny, painful, punchline last.

Draft candidates, judged against the brief (rewrite the notice; joke lands
on the final words; fresh take, not a stock gag; no padding; wince of
recognition for anyone who just lost work to a login screen):

1. "Your session has expired. Please log in again to find out whether the
   last 40 minutes of typing ever existed."
   Painful and specific, but "ever existed" is a soft landing.
2. "You've been logged out to protect your account. The paragraph you were
   writing was not considered worth protecting."
   Strong security irony; slightly long, "protecting" repeats.
3. "Session expired. Please log in again: the 2,000-word form you just
   completed has achieved privacy."
   "Achieved privacy" is fresh, but the number feels invented.
4. "We logged you out to keep your data safe. Your unsaved data,
   tragically, was data."
   Neat tautology, but abstract -- no concrete lost work to wince at.
5. "Your session has expired. Log in again to resume from the blank page
   we preserved for you."
   "Preserved blank page" stings; setup telegraphs the twist a bit.
6. "Session expired at the exact moment you pressed Submit. Please log in
   again to learn if anything happened."
   Very lived-in timing, but the final words trail off.
7. "Please log in again. We saved your place; unfortunately, your place
   was paragraph nine of a form that no longer exists."
   Specific, but spends characters explaining itself.
8. "For your security, we logged you out mid-sentence. Please log in again
   to finish it alone."
   Short and sad-funny; "alone" is more melancholy than painful.
9. "Your session expired while you typed. Please log in again and re-enter
   everything, this time with feeling."
   "With feeling" is a borrowed stock phrase; brief penalises that.
10. "Session expired for your security. Please log in again; your unsaved
    form has been safely destroyed."
    Security/destroyed clash is the sharpest angle; "destroyed" is blunt
    where a bureaucratic euphemism would hurt funnier.

Initial pick: candidate 10 -- the security framing is the freshest take and
the contradiction lands at the end.

Revision: candidate 10's "safely destroyed" is blunt, and "unsaved form"
is generic. Merging in candidate 1's concrete "40 minutes of typing" and
swapping the blunt ending for the system's own bureaucratic euphemism --
your work was not destroyed, it was "safely protected from ever being
submitted" -- makes the security logic indict itself, and the cruelest
word, "submitted", now lands last. Dropping "Please" also tightens it:
the system that just ate 40 minutes does not get to be polite.
"""

import os

TEXT = (
    "Session expired for your security. Log in again: your 40 minutes "
    "of typing have been safely protected from ever being submitted."
)

assert 1 <= len(TEXT) <= 199, len(TEXT)
assert "\n" not in TEXT

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")
