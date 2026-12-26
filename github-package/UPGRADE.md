# Upgrade

## Upgrade your workspace

Works from any earlier version. Your briefs, versions, notes, decisions, settings and connections stay in place.

1. In your workspace, open each brief you could not afford to lose and download its case record. This is a precaution.
2. Download [Founder_Intelligence_Agent_Skill.zip](releases/Founder_Intelligence_Agent_Skill.zip?raw=true). Do not unzip it.
3. In Claude, open **Plugins**. Click **Add > Upload plugin** and choose the new ZIP. It appears as **founder-intelligence-agent**.
   - If the older **founder-prep** is in your list, delete it from its three-dot menu. The two would answer the same requests. This does not delete your workspace.
4. Start a new chat and paste:

```text
Update my existing workspace, which may still be called Founder Prep, to the version in the founder-intelligence-agent skill. Rename it to Founder Intelligence Agent. Keep my cases, settings and connections. List my cases before and after, and tell me if anything differs.
```

5. Reload the workspace. **Settings** should end with "version 1.3.3".

**What you will notice**

- The workspace has a new name and the same link. Connected Artifacts can still be read. If one also receives results from you, send it the integration instruction once more, because it only accepts records under the name it was set up with.
- Older briefs show **Unrecorded** for the person and the source of introduction. Nobody is guessed. You can add a source with **Edit introduction**.
- Older briefs can be downloaded as PDF straight away.
- File names no longer contain "CallPrep".
- The audit trail starts from the upgrade.

## Update this repository

These steps keep the same repository, with its history and stars.

**Rename it first.** On your repository page, open **Settings > General**. Under **Repository name**, type `Founder-Intelligence-Agent` and click **Rename**. GitHub forwards the old address to the new one, as long as you do not create another repository with the old name.

**Then replace the files.**

1. Unzip `Founder_Intelligence_Agent_GitHub.zip` on your computer. `README.md` is at the top, with the folders beside it.
2. On your repository page, click **Add file > Upload files**.
3. Open the unzipped folder, select everything inside it, and **drag** it onto the page. Do not use "choose your files", because that leaves out folders.
4. Click **Commit changes**. Files with the same name are replaced.
5. Delete these leftovers from earlier versions if you see them. Open each one, then choose **Delete file** or **Delete directory** in its menu:
   - the whole `founder-prep` folder, now `founder-intelligence-agent`
   - `integration/founder-prep-link.js`
   - `releases/Founder_Outreach_Skill.zip`
   - `Founder_Outreach_Agent_Skill.zip` at the top level and in `releases`
   - `tests/test_demo_mode.py`
   - `images/call-brief.png`, `images/connected-artifacts.png` and `images/demo-mode.png`
   - files in `samples/outputs` whose names contain `CallPrep`
6. Open the repository's front page. Check that both pictures show and that the Skill download in Step 1 starts.

`.gitignore` begins with a dot, so your computer may hide it. The repository works without it.
