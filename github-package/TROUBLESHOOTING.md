# Troubleshooting

| What you see | What to do |
| --- | --- |
| Claude rejects the ZIP | Upload [Founder_Intelligence_Agent_Skill.zip](releases/Founder_Intelligence_Agent_Skill.zip?raw=true), still zipped. The green Code button gives a different file |
| I cannot find where to upload | **Plugins** in the sidebar, then **Add**, then **Upload plugin**. If you see **Customize**: **Customize > Skills > + > Create skill > Upload a skill** |
| No upload option | On individual plans, turn on **Code execution and file creation** (or **Create and edit files**) in **Settings > Capabilities**. On Team or Enterprise, ask an owner. See [Plans and permissions](README.md#plans-and-permissions) |
| A link in this repository gives a 404 | The file was not uploaded with its folder. See [Update this repository](UPGRADE.md#update-this-repository) |
| Claude ignores "Prep this founder" | Check that **founder-intelligence-agent** is on in **Plugins**, start a new chat, and say "Use the founder-intelligence-agent skill" |
| My briefs have disappeared | Look at the banner. If it says DEMO, click **Switch to Live** |
| I deleted an entry by mistake | In Demo, click **Reset demo**. In Live it cannot be restored, but files you downloaded or saved to Google Drive are still there. If you kept its case record, use **Reopen a saved case record** in **History** |
| "Your saved briefs could not be loaded" | Nothing was deleted. Check your connection and click **Try again** |
| "Temporary session" at the top | The page has no storage in this view. Open it in Claude while signed in |
| "Choose who is running this brief" | Pick a name under **Run by**, or add one inside the list |
| "Claude was not allowed to run from this page" | Click **Prepare brief** again and allow it, or use the chat request |
| "Your Claude usage limit..." | Wait for your limit to reset. Your form is still there |
| Brief is marked "Preliminary" | The search found nothing usable. Add a company, city, link or file and rerun |
| Brief is marked "Quick pass" | Normal in the workspace. It used search results without opening the pages. Use chat for full research |
| A file says "Not read" or "Partly read" | Read the note beside it. Try **Retry** or **Replace**, or **Paste excerpt**. Save old `.xls`, `.doc` and `.ppt` files in the newer format |
| A link was not opened | The page cannot open links itself. Click **Paste excerpt**, or add the page as a PDF |
| Wrong person researched | Add the company name or a profile link and rerun |
| A new version appeared after a small edit | You had already downloaded that report. The exported version is kept as it was |
| I cannot edit a brief | You are looking at an older version. Click **Open the latest version to edit** |
| Download does nothing | Accept Claude's save prompt. If you declined, click again |
| Question marks in the PDF | The PDF font covers Latin and Greek letters. Use the Word file for other scripts |
| Google Drive says "Not available" | The page cannot see a Drive connector. Connect it under **Plugins**, reload, then **Check again**. Otherwise use **Download both** |
| One report failed to save to Drive | Open **Files and Drive** in the brief and retry that format only |
| Connection says "Needs setup" | Click **Copy integration instruction**, paste it in the chat where you built that Artifact, then **Refresh** |
| Connection says "Reference link only" | For a Doc, Sheet or Drive file, use **Copy chat sync request** |
| A write is "Pending" | You approved it, but it waits for you to paste the copied request in chat |

Menu names can change. These steps were checked on 26 December 2026 against Claude's [guide to using skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude).
