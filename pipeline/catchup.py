"""The catch-up gate (Will, main chat, 2026-12-08: catch-up by one extra at
a time; coded as a check in the family of the coded gates of order
GZ-2026-12-08-0009, beside the workaround-first gate).

The rule: if posting falls behind, the catch-up shape is one extra post per
scheduled slot until the backlog clears. A turn that would post more than the
slot's own post plus one extra stands refused in code.

The check, in code: a turn is checked before posting through check_turn,
carrying three counts: the slot's own post count (what the slot itself
carries), the backlog count (posts owed from earlier slots), and the count
the turn proposes to post. The allowance is the slot's own posts plus one
extra when a backlog stands, and the slot's own posts alone when no backlog
stands, because the extra exists only against a backlog. A proposed count
above the allowance is refused (CatchupRefused), and the refusal names the
proposed count, the allowance, and the backlog standing. A proposed count at
or under the allowance passes, and the returned record carries how much of
the backlog the turn clears and how much stands after.

Terms note: the pipeline carries no word of its own for a slot or a backlog.
social.py works in runs over a queue of due posts, and pending.py tracks
story ids owed a publish, not post counts owed a turn. The counts here stand
in plain words, as the rule states them.

Stdlib only.
"""
from __future__ import annotations

EXTRA = 1


class CatchupRefused(RuntimeError):
    """A turn proposing more posts than the slot's allowance. The turn is
    refused, never softened, and the refusal names the proposed count, the
    allowance, and the backlog standing."""


def _count(name, value):
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise CatchupRefused(
            f"the turn cannot be checked: the {name} count stands as "
            f"{value!r}, not a whole count of zero or more; a count names "
            f"its posts before the turn can be checked")
    return value


def allowance(slot_posts, backlog) -> int:
    """What one turn may post: the slot's own posts, plus one extra when a
    backlog stands. With no backlog standing, no extra stands."""
    slot_posts = _count("slot", slot_posts)
    backlog = _count("backlog", backlog)
    return slot_posts + (EXTRA if backlog > 0 else 0)


def check_turn(slot_posts, backlog, proposed) -> dict:
    """The turn's guard, run before posting. Returns the turn's record when
    the proposed count stands at or under the allowance; raises
    CatchupRefused, naming the proposed count, the allowance, and the
    backlog standing, when the turn proposes more."""
    slot_posts = _count("slot", slot_posts)
    backlog = _count("backlog", backlog)
    proposed = _count("proposed", proposed)
    allowed = allowance(slot_posts, backlog)
    if proposed > allowed:
        if backlog > 0:
            shape = (f"the slot's own {slot_posts} plus one extra against "
                     f"the backlog of {backlog} standing")
        else:
            shape = (f"the slot's own {slot_posts} alone, because no "
                     f"backlog stands and the extra exists only against "
                     f"a backlog")
        raise CatchupRefused(
            f"the turn cannot post {proposed} posts: the allowance is "
            f"{allowed} ({shape}); catch-up moves one extra post per slot "
            f"until the backlog clears, never a burst")
    cleared = min(backlog, max(0, proposed - slot_posts))
    return {"status": "allowed",
            "slot_posts": slot_posts,
            "backlog": backlog,
            "proposed": proposed,
            "allowance": allowed,
            "cleared": cleared,
            "backlog_after": backlog - cleared}
