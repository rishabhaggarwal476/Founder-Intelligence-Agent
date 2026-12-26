# Saving a case to the workspace

The workspace is the person's own "Founder Intelligence Agent" artifact. Find it by title among their artifacts. If there is none, look for "Founder Prep", its title before version 1.3.3, and offer to update it. If there are several, use the most recent one they own and say which.

Storage paths: `settings/main`, `cases/<id>` (one entry per case), `runs/<id>-vNN` (one full record per version), `links/<id>` (connections), `linked/<link id>--<record id>` (copied records), `sent/<case id>--<link id>--<kind>` (approved sends) `demos/<id>` (extra examples), `team/<id>` (names to choose from), `drafts/<id>` (unfinished forms), `audit/<id>` (the audit trail) and `demospace/…` (changes made in Demo, managed by the page alone).

Read `team/` to find the person running the brief and use their `id` and `name` in `runBy`. Add a member only if asked. After saving a case, add one `audit/<new id>` record: `{id, at (ISO time), tz, mode: "live", actor: "Founder Intelligence Agent", kind: "Automated", action: "Brief prepared in chat", company, founder, caseId, run: "<id>-vNN", version, field, from, to, about, outcome: "Done"}`. Never put draft text, notes, questions or an introducer's name in it. Never change or delete existing audit records.

1. Read `cases/<id>` first. If it exists, save its data to a file and pass it as `--index`.
2. `node ${CLAUDE_SKILL_DIR}/scripts/workspace-records.js out/ [--index existing.json] case.json` prints each storage path with its file.
3. Write each file to its path with the artifact database tool. For an entry that exists, pass its current version. Write `runs/` before `cases/`. Never overwrite an existing run; raise the version instead.
4. Read `cases/<id>` back, then tell the person it is in History.

Before a refresh, load the latest run from here, because the person may have edited wording, notes or their decision in the page. If the database cannot be reached, attach the `.case.json` file and point to "Reopen a saved case record" in History.

## Deleting an entry

The person deletes entries in the page: three-dot menu, **Delete entry**, confirm. Delete one from chat only when they ask for that exact entry and confirm it. Remove its `runs/<id>-vNN` records and `sent/<id>--…` records, then `cases/<id>` last. Add an `audit/` record with action "Entry deleted". Leave existing audit records and Google Drive files alone. Never restore an entry the person deleted.

## Extra demos

Demo shows four built-in invented examples plus anything in `demos/`. Reset demo restores all of them from these originals. When the person attaches demo JSON files and asks to load them, check that each has `id`, `title`, `text`, `expect` and `finished`, write each to `demos/<id>`, and read the list back. Ask the person to reload the page. These stay in that person's workspace. Never copy them into a shared file.
