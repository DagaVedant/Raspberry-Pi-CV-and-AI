"""
The booth's brain: ONE function that decides the next state from what the booth senses.
It does not touch the camera, so it can be tested thousands of times with made-up situations.

    IDLE --someone moves--> READY --thumbs up / button--> COUNTDOWN --3 s--> SHARE --8 s or button--> READY
                              \\--nobody seen for 20 s--> IDLE
Testing found a bug in the first version: it counted the 20 s from the moment it entered READY, not from the
moment the person was last seen, so a booth could wait far too long after everyone had left.
"""
COUNTDOWN_SECONDS = 3
SHARE_SECONDS = 8
NOBODY_SECONDS = 20


def next_state(state, seconds_in_state, sensed):
    """state: IDLE, READY, COUNTDOWN or SHARE. seconds_in_state: how long we have been in it.
    sensed: a dictionary with "motion" (True/False), "person" (True/False), "gesture" (a name), "button" (True/False),
            and "nobody_for": how many seconds since a person was last seen.
    Returns (new state, what to do): what to do is "", "start countdown", "take photo" or "show attract screen"."""
    # STEP 1: waiting for someone
    if state == "IDLE":
        if sensed["motion"] or sensed["person"]:
            return "READY", ""
        return "IDLE", ""

    # STEP 2: someone is there: wait for the signal, or give up when they leave
    if state == "READY":
        if sensed["gesture"] == "thumbs_up" or sensed["button"]:
            return "COUNTDOWN", "start countdown"
        if not sensed["person"] and sensed["nobody_for"] > NOBODY_SECONDS:
            return "IDLE", "show attract screen"
        return "READY", ""

    # STEP 3: counting down: the photo when the time is up
    if state == "COUNTDOWN":
        if seconds_in_state >= COUNTDOWN_SECONDS:
            return "SHARE", "take photo"
        return "COUNTDOWN", ""

    # STEP 4: showing the photo and its QR code; then ready for the next person
    if state == "SHARE":
        if seconds_in_state >= SHARE_SECONDS or sensed["button"]:
            return "READY", ""
        return "SHARE", ""
    return "IDLE", "show attract screen"           # an unknown state: start again safely
