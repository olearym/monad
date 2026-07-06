# Lineage

Status: accepted current-state spec.

## Major-Line Statuses

- `draft`: proposed major line, not recommended for adoption.
- `current`: recommended active major line for new adopters.
- `retired`: preserved valid major line, not current for new adopters.
- `withdrawn`: proposed major line that never became current.

## Current Major-Line Status

Monad v2 is current. New adopters inherit active v2 only. They do not
inherit v1 constitutional bodies or v1-only active materials.

Monad v1 is retired. It remains valid for existing adopters pinned to
v1. It is preserved by tag, SHA, release, and lineage record.

Release SHAs name the commit reached by peeling the release tag.

## Release Records

Exact release fields live in lineage records:

- `docs/lineage/monad-v1.md`: v1 preserved tag, SHA, release URL, and
  retirement status.
- `docs/lineage/monad-v2.md`: v2 release tag, SHA reference, release
  URL, current status, and descent relation.

Each current or retired major line must have a lineage record that names
its status, release tag, release SHA or SHA reference, release URL, and
descent relation where one exists.
