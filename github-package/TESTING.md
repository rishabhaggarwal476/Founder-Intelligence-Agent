# Check it on your own account

No technical knowledge needed. About 20 minutes. For what has already been tested, see the [test report](TEST_REPORT.md).

## 1. Installation

- [ ] The setup prompt creates two private Artifacts: Founder Intelligence Agent and Sample Deal Review.
- [ ] Founder Intelligence Agent shows the green line "LIVE · Your workspace" and "Saved to this workspace".

## 2. Demo

- [ ] Click **Demo**. The banner is amber and your own briefs are gone from view.
- [ ] Change a sample draft, switch to Live and back. The change is still there.
- [ ] Click **Reset demo** and confirm. The sample is restored. Switch to Live: your briefs are as you left them.
- [ ] Click a founder, a team member, an introduction source, a report and a next step. Each opens or filters something.
- [ ] Rest the pointer on a count. A description appears after a moment.
- [ ] Open a sample's three-dot menu and choose **Delete entry**. Cancel, then do it again and confirm. The counts drop, it stays gone after a reload, and **Reset demo** restores it.
- [ ] Click **See examples** and run one. A name-only example asks who you mean or says the identity is unconfirmed.

## 3. A full brief in Live

- [ ] **Prepare brief** asks for Run by and a source of introduction if they are missing.
- [ ] Add a spreadsheet, a deck and three questions. Each file shows how much was read.
- [ ] The result has ten questions with yours first, and three marked Priority.
- [ ] Approve the draft, then change a word. It returns to Draft.
- [ ] Click **Download both**. The Word file opens in Word, the PDF can be searched, and both share a name and version.
- [ ] Change a next step. **Version 2** starts, and version 1 is in **History** as it was.
- [ ] **Audit trail** lists the run, the edits, the approval and the download.
- [ ] Reload the page. Everything is still there.

## 4. Google Drive, if you use it

- [ ] In **Settings**, connect a folder. Saving after each run starts off.
- [ ] Save a brief. Open both links and check the files are in Company, then Founder.
- [ ] Save again. There is still one copy of each.

## 5. Connected Artifacts

- [ ] Press **Refresh** on Sample Deal Review. The status becomes "Working: live link", or the page says why not.
- [ ] Send an approved item and find it in Sample Deal Review. Send it again. It says "already there and unchanged".

## For maintainers

Needs Python Playwright, python-docx, python-pptx, openpyxl and the `pdftotext` tool. From the repository folder:

- `python3 tests/test_workspace.py founder-intelligence-agent`
- `python3 tests/test_modes_and_drive.py founder-intelligence-agent`
- `python3 tests/test_connections.py founder-intelligence-agent`
- `python3 tests/test_clicks_and_tips.py founder-intelligence-agent`
- `python3 tests/test_delete.py founder-intelligence-agent`
- `python3 tests/check_links.py .` (no extra software)

After editing `founder-intelligence-agent/src`, run `node founder-intelligence-agent/scripts/build-workspace.js`, zip the `founder-intelligence-agent` folder again, and replace `releases/Founder_Intelligence_Agent_Skill.zip`.
