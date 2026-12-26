# Test report, version 1.3.3

Run on 26 December 2026 against the files in this package.

**How to read this.** The page was driven in a real browser. Claude's answers, storage, downloads, Google Drive and the link between two Artifacts were replaced by stand-ins that return fixed answers. That proves how the page behaves. It does not prove the quality of live research, or that a live Google Drive accepts the files.

## Results

| Suite | Passed |
| --- | --- |
| Main workflow, reports, dashboard, drafts, failures, guide, layout | 103 of 103 |
| Twelve questions, Google Drive, Demo and Live | 56 of 56 |
| Connected Artifacts and the built-in examples | 47 of 47 |
| Clickable items and descriptions, in Demo and in Live | 87 of 87 |
| Deleting an entry, in Demo and in Live | 33 of 33 |

## Scenario A

New member, mutual introduction, spreadsheet, deck, profile, three questions.

| Step | Result |
| --- | --- |
| Add a member inside Run by | Selected at once. Typed text kept |
| Read a spreadsheet, a deck and a profile | Sheet, cell and slide references reached the reading step. An empty sheet and a blank slide were flagged |
| Prepare the brief | Ten questions with the investor's three first. Files, questions and the introducer stayed out of web search |
| Accept, complete and reopen a next step | Kept, with no new research |
| Approve, then edit the draft | Approval reset |
| Download Word, PDF and both | Same version and name. PDF searchable, with ₹. Introducer absent |
| Edit after export | Version 2 started. Version 1 unchanged |
| Reload and reopen | All edits, notes and steps present |
| Audit history | Run, edits, approval, reset and exports listed. No draft, note or question text stored |

## Scenario B

Twelve questions, an unreachable link, an inactive member, declined Drive access, a partial upload.

| Step | Result |
| --- | --- |
| Twelve questions and one repeat | All twelve kept once. Ten in the core, including the one marked priority at number twelve |
| Link that cannot be opened | Marked not opened, with a paste option |
| Inactive member | Not offered for a new run |
| Drive access declined | Explained. Nothing connected. Downloads still worked |
| PDF upload fails | Word shown as Saved, PDF as Failed. Retry sent only the PDF. No duplicates |

## Demo, Live, Demo, Reset, Live

- No live record, person, filter, form or connection appeared in Demo, on any of seven screens.
- No sample appeared in Live, on the same screens.
- Live records were identical before and after the whole sequence.
- A run stopped by switching, whose answer still arrived late, appeared in neither mode.

## The new name

- Every text file, script, page, Word file and PDF in this package was searched for the earlier names. They remain only where they are needed to upgrade: the version history, the upgrade guide, and two setup notes that let Claude find an older workspace.
- All suites above were run again on the renamed files, from the unzipped package.
- The tests found that the longer name could shorten record IDs sent to another Artifact. This was fixed and a check added.
- Entries written to the audit trail before the rename show the new name.

## Deleting an entry

- Cancel and Escape changed nothing. Confirming removed every version of that entry and nothing else.
- Counts, filters, History and team totals updated at once. The entry stayed gone after a reload, even with an unsaved edit pending.
- Live and Demo deletions did not affect each other. Reset demo restored samples only.
- Each deletion was recorded once in the right audit trail. Google Drive was never called.
- A deletion that failed part-way kept the entry, said so, and worked on the second try.

## Clickable items and descriptions

- In both modes, names, sources, counts, decisions, statuses, reports, next steps, history, team, activity and source numbers were clicked and led to the right place.
- Back returned to the same search, filter, page and scroll position.
- Each kind of description appeared after the delay, stayed on screen, did not cover its own item and stayed within 15 words. Keyboard focus and press and hold worked too.
- The workspace has no charts, so there are none to click.

## Other checks

- Records without the new fields opened, showed Unrecorded and exported to PDF.
- Text contrast: the lowest text and background pair is 4.67 to 1.
- Every screen fits a phone, a tablet and a laptop, with the mode switch visible.
- The page loaded, saved and reloaded in a copy of Claude's own Artifact viewer, using its storage.
- Word files were checked for structure and opened in LibreOffice.
- Every relative link, section link and file name in these guides was checked against the unzipped package.
- The Skill was unzipped into an empty folder and built a report there.

## Not verified

- Installing the Skill and running the setup prompt on a second Claude account.
- How well live runs handle the investor's own questions and warm introductions. One live run has completed and saved in a published workspace, but its content was not reviewed.
- Saving to a real Google Drive.
- A live link between two real Artifacts.
- Opening the files in Microsoft Word or Adobe Reader.
- Downloads from the page inside claude.ai.
- These pages and links as shown on GitHub.

[Testing](TESTING.md) has steps for checking each of these.
