"""Which venue pages are unique seating guides, and which are list records.

A list record only swaps the venue name, roof, and capacity into one template.
The page stays on disk, shows an archive label, and is noindex until a seating
upgrade quotes an official page. A seating upgrade older than
SEATING_MAX_AGE_DAYS before AS_OF is noindex and labeled archived.
"""
from datetime import date
import config

LIST_RECORD_LABEL = "Archive label: list record."
STALE_LABEL = "Archive label: seating check expired."
CHECKED_HEADING = "How this venue was checked"
BYLINE = "the Which Seating editorial team"


def checked_dates():
    import refresh_20261120 as a
    import refresh_20261121 as b
    import refresh_20261206 as c
    out = {}
    out.update(a.CHECKED)
    out.update(b.CHECKED)
    out.update(c.CHECKED)
    return out


def unique_slugs():
    return set(checked_dates())


def seating_is_current(iso_date):
    if not iso_date:
        return False
    age = (date.fromisoformat(config.AS_OF) - date.fromisoformat(iso_date)).days
    return age <= config.SEATING_MAX_AGE_DAYS


def indexable_slugs():
    return {slug for slug, iso in checked_dates().items() if seating_is_current(iso)}
