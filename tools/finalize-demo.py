#!/usr/bin/env python3
"""Apply the demo details a seed cannot express.

EmDash seeds set published entries to "now", which gives every demo post the
same timestamp. This script staggers the publication dates, and (for a deployed
copy) records the public site URL used for canonical links.

    python3 tools/finalize-demo.py --database data.db
    python3 tools/finalize-demo.py --database data.db --url https://preview.example.com

Run it after `emdash init` and `emdash seed`, and only against a demo database.
"""

from __future__ import annotations

import argparse
import json
import sqlite3

DATES = {
	"why-fluent-2-still-sets-the-bar": "2026-11-24T10:00:00.000Z",
	"a-theme-is-a-contract": "2026-11-19T10:00:00.000Z",
	"one-palette-two-schemes": "2026-11-14T10:00:00.000Z",
	"typography-for-reading": "2026-11-09T10:00:00.000Z",
	"design-the-content-model-first": "2026-11-04T10:00:00.000Z",
	"motion-that-earns-its-place": "2026-10-29T10:00:00.000Z",
	"shipping-content-at-the-edge": "2026-10-23T10:00:00.000Z",
}


def set_option(connection: sqlite3.Connection, name: str, value: str) -> None:
	connection.execute(
		"""
		insert into options (name, value, revision) values (?, ?, ?)
		on conflict(name) do update set value = excluded.value, revision = excluded.revision
		""",
		(name, json.dumps(value), f"finalize-{name}"),
	)


def main() -> None:
	parser = argparse.ArgumentParser()
	parser.add_argument("--database", default="data.db")
	parser.add_argument("--url", default=None, help="Public origin for canonical links")
	args = parser.parse_args()

	connection = sqlite3.connect(args.database)
	updated = 0
	for slug, published in DATES.items():
		cursor = connection.execute(
			"update ec_posts set published_at = ?, updated_at = ? where slug = ?",
			(published, published, slug),
		)
		updated += cursor.rowcount

	if args.url:
		set_option(connection, "emdash:site_url", args.url.rstrip("/"))

	connection.commit()

	rows = connection.execute(
		"select slug, published_at from ec_posts order by published_at desc"
	).fetchall()
	connection.close()

	print(f"updated {updated}/{len(DATES)} post dates in {args.database}")
	for slug, published in rows:
		print(f"  {published}  {slug}")


if __name__ == "__main__":
	main()
