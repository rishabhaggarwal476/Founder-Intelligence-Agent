# Setup (once per person)

Do this in one conversation, without redesigning anything.

1. **Ask once** for optional settings, in a single question form or message: name, firm, interests, geography, signature, private Drive folder name. Allow Skip. Defaults are in `assets/settings-defaults.json`. Leave name and firm blank if not given.
2. **Create the workspace** from `assets/workspace.html`, byte for byte. Do not write a new page from a description.
   - Find the artifact publishing tool in this session. Tool names vary: one may be called Artifact, or start with `mcp__claude-artifacts__`.
   - Publish the file as a new private artifact titled "Founder Intelligence Agent". Copy it into the working folder first if the tool needs that.
   - Declare the capabilities in `assets/capabilities.json`. Some tools accept storage and downloads at creation but need a second call to add the Claude access (`sample`). Declare everything in the file before finishing. The `mcp` entry names the Google Drive connector; it does nothing until the person has connected Drive and allowed it.
3. **Save settings** to the workspace database at `settings/main`, using the fields in `assets/settings-defaults.json` with `done` set to true. If you cannot write there, tell the person the workspace will show the same panel on first open.
4. **Create the sample connection** (skip if the person declines). Take `assets/sample-deal-review.html`, replace the text `/*__ALLOW__*/` with the new workspace's ID in double quotes, and publish it as a second private artifact titled "Sample Deal Review". Declare a database whose `founder_intelligence_agent_inbox` path is readable and writable by the owner only. Then run chat sync from `references/integration.md` with `assets/example/sample-deal-review.records.json`, using connection ID `sample-deal-review`, direction `both` and sync `auto`. This saves the connection and nine invented records.
5. **Check it.** Read the declaration back and confirm storage, downloads, Claude access and the Drive entry are listed. Read `settings/main` and `links/sample-deal-review` back.
6. **Finish** by telling the person the workspace is ready, that the first "Prepare brief" click asks for permission to use Claude, that the **Demo | Live** switch at the top opens ready examples without touching real cases, that the **Guide** covers every screen, that each run asks who is running it and how they met the founder, that pressing Refresh in Connected Artifacts tests the live link, and one example: "Prep this founder".

## Updating an existing workspace

Find the person's workspace by title. Before version 1.3.3 it was titled "Founder Prep". Publish with the title "Founder Intelligence Agent", so an older one is renamed; its link stays the same. Read the live page's declaration first. Declare the capabilities in `assets/capabilities.json`, then publish the new `assets/workspace.html` to the same artifact with its current version. If the sample connection exists, also publish the new `assets/sample-deal-review.html` to that artifact, with this workspace's ID filled in as in step 4. First declare its `founder_intelligence_agent_inbox` path as in step 4, keep the rule for its earlier inbox (`founder_prep_inbox`), and copy across any records that inbox holds. If an older skill named founder-prep is still installed, tell the person to remove it. Cases, settings, team, audit trail and connections stay in place. Read the `cases` list before and after, and confirm it is the same. Briefs from before version 1.3.0 show Unrecorded for the person and source; do not fill these in. Never create a second workspace to update one.

## If something is missing

- **No artifact tool:** say so. Everything still works in chat, and each case is attached as Word plus a `.case.json` record that can be reopened later.
- **Claude not allowed inside pages:** the workspace still stores, edits and downloads. Its button copies a ready request for chat.
- **Storage unavailable:** the page says "Temporary session". Use the case record and "Reopen a saved case record".
- **Live links unavailable in this view:** use chat sync. The page says so itself.
- **Google Drive not connected:** carry on. See `references/drive.md`.

Never carry over another person's settings, cases, links or folder IDs. A ZIP cannot transfer a permission or a connection; each person grants their own.
