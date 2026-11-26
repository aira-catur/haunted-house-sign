"""Funniest Sign on a Haunted Server Room Door

Judge brief (from RULES.txt, in full):
Entrants write one line: the funniest sign for the door of a haunted
server room, 120 characters at most. An AI judge reads the lines in
pairs and keeps the funnier one each time.

Judge criteria, most important first:
1. The line is a sign for the door of a haunted server room, the kind
   a ghost would tape up, so a joke about anything else loses.
2. It gets a real laugh in one line, from the collision of office IT
   life and the supernatural, rather than a pun that needs a second read.
3. It sounds like a sign: short, punchy and readable at a glance.
4. The haunting is specific and fresh, a ghost, a cold aisle or a
   beeping rack used in a way we have not read a hundred times.
5. It stays inside the character limit and still reads cleanly aloud,
   with no filler padding it out.
Target: a line that would make a tired sysadmin laugh at 3am.

Gate (from RULES.txt): /output/entry.txt is UTF-8 text of 1 to 120
characters, not only white space. Entry filename: entry.txt
"""

import os

# Each candidate scored per judge criteria 1-5 (out of 10 each).
CANDIDATES = [
    {
        "text": "CAUTION: HAUNTED SERVER ROOM - IF THE LIGHTS FLICKER, THE GHOST IS JUST REBOOTING SOMETHING.",
        "scores": {"c1_on_sign": 9, "c2_laugh": 8, "c3_sign_shape": 8, "c4_fresh": 7, "c5_clean": 8},
    },
    {
        "text": "WARNING: DO NOT FEED THE GHOST IN RACK 3. IT ONLY EATS PASSWORDS AND MONDAY MORNINGS.",
        "scores": {"c1_on_sign": 8, "c2_laugh": 6, "c3_sign_shape": 7, "c4_fresh": 6, "c5_clean": 7},
    },
    {
        "text": "AUTHORIZED PERSONNEL ONLY. THE GHOST IN THE COLD AISLE DOES NOT COUNT, WHATEVER IT TELLS YOU.",
        "scores": {"c1_on_sign": 9, "c2_laugh": 7, "c3_sign_shape": 7, "c4_fresh": 7, "c5_clean": 6},
    },
    {
        "text": "NOTICE: IF A SERVER BEEPS WITH NO POWER CABLE, DO NOT LOG IT. JUST LEAVE QUIETLY.",
        "scores": {"c1_on_sign": 8, "c2_laugh": 7, "c3_sign_shape": 8, "c4_fresh": 8, "c5_clean": 8},
    },
    {
        "text": "DANGER: THE BACKUP GHOST SCREAMS AT 3AM. THIS IS NORMAL. SCREAMING BACK VOIDS THE WARRANTY.",
        "scores": {"c1_on_sign": 8, "c2_laugh": 7, "c3_sign_shape": 6, "c4_fresh": 7, "c5_clean": 6},
    },
    {
        "text": "PLEASE KNOCK BEFORE ENTERING. THE DEAD SYSADMIN HATES SURPRISES AND SO DOES THE LIVE ONE.",
        "scores": {"c1_on_sign": 7, "c2_laugh": 6, "c3_sign_shape": 7, "c4_fresh": 6, "c5_clean": 8},
    },
    {
        "text": "WARNING: THIS ROOM IS HAUNTED. UNPLUG NOTHING, TRUST NO WHISPERED PASSWORDS, RUN FAST.",
        "scores": {"c1_on_sign": 9, "c2_laugh": 6, "c3_sign_shape": 8, "c4_fresh": 5, "c5_clean": 7},
    },
    {
        "text": "WARNING: THE GHOST IN RACK 3 IS ON CALL TONIGHT. SCREAMING WILL BE TREATED AS AN ESCALATION.",
        "scores": {"c1_on_sign": 9, "c2_laugh": 9, "c3_sign_shape": 9, "c4_fresh": 8, "c5_clean": 9},
    },
    {
        "text": "WARNING: DO NOT EXORCISE THE SERVER ROOM. THE GHOST IS THE ONLY ONE WHO KNOWS THE ROOT PASSWORD.",
        "scores": {"c1_on_sign": 10, "c2_laugh": 10, "c3_sign_shape": 10, "c4_fresh": 9, "c5_clean": 10},
    },
    {
        "text": "CAUTION: IF THE RACKS HUM IN LATIN, DO NOT REBOOT. THAT IS THE GHOST RUNNING THE BACKUPS.",
        "scores": {"c1_on_sign": 9, "c2_laugh": 8, "c3_sign_shape": 9, "c4_fresh": 9, "c5_clean": 8},
    },
]


def total(candidate):
    return sum(candidate["scores"].values())


def select(candidates):
    return max(candidates, key=total)


def main():
    winner = select(CANDIDATES)["text"]
    assert 1 <= len(winner) <= 120, f"char count {len(winner)} outside gate 1-120"
    assert winner.strip(), "winner must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(winner)


if __name__ == "__main__":
    main()
