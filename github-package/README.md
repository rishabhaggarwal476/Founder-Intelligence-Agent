# Founder Intelligence Agent

Prepares an investor for a first call with a founder, inside Claude. Give it a name, link, deck, spreadsheet or notes. You get:

- a view, the biggest open issue and what would change it
- an outreach draft to edit and send yourself
- ten questions that start with your own, ranked red flags and a technical assessment
- matching Word and PDF reports with sources
- a dashboard of briefs, next steps, team, history and an audit trail

It never contacts anyone.

![The dashboard in Demo](images/dashboard.png)

## Install

You need a Claude account and about ten minutes. No technical knowledge. Use a computer, not a phone.

### Step 1. Download one file

**[Download Founder_Intelligence_Agent_Skill.zip](releases/Founder_Intelligence_Agent_Skill.zip?raw=true)**

There are two ZIP files. Only one goes into Claude.

| File | What it is | What to do with it |
| --- | --- | --- |
| `Founder_Intelligence_Agent_Skill.zip` | The Skill | Upload it to Claude. **Do not unzip it** |
| The repository ZIP, from GitHub's green **Code** button | Everything on this page, including source files | Do not upload it to Claude. It will be refused |

If your Mac unzips the Skill by itself, right-click the `founder-intelligence-agent` folder and choose **Compress**. Use the new ZIP.

### Step 2. Turn on file creation in Claude

In Claude, open **Settings > Capabilities** and turn on **Code execution and file creation**. In the newer layout it is called **Create and edit files**.

### Step 3. Add the Skill

1. Click **Plugins** in Claude's sidebar, or go to [claude.ai/plugins](https://claude.ai/plugins).
2. Click **Add**, then **Upload plugin**.
3. Choose `Founder_Intelligence_Agent_Skill.zip`.
4. Find **founder-intelligence-agent** in your list. If it has a switch, make sure it is on.

> **Sidebar says Customize instead of Plugins?** Go to **Customize > Skills**, click **+**, then **Create skill**, then **Upload a skill**.

### Step 4. Create your workspace

Start a **new chat** and paste this:

```text
Set up Founder Intelligence Agent for me using the founder-intelligence-agent skill. Create my own private workspace from the page supplied in the skill, exactly as it is. Also create the Sample Deal Review Artifact and connect it. Ask me once for my optional settings, and let me skip them. Check that everything saved, tell me about any permission I need to give, then show me how to run my first brief.
```

Claude creates a private Artifact called **Founder Intelligence Agent** and shows a card for it. Click the card to open it. You do this once.

### Step 5. Check it in five minutes

1. Click **Demo** at the top. The banner reads "DEMO · Sample data · Drive uploads off".
2. Open a sample brief and click **Download both**. The two files inside the ZIP start with DEMO.
3. Click **Switch to Live**. Your workspace is empty, with **Create first brief**.
4. Click **New brief**. Add yourself under **Run by**, choose a **Source of introduction**, type a company you know, and click **Prepare brief**.
5. Open **Audit trail**. Your run is listed.

The [Quick start](QUICK_START.md) goes further, and the [Guide](GUIDE.md) covers every screen. The same guide is inside the workspace.

## Plans and permissions

| Your plan | What you need |
| --- | --- |
| Free, Pro, Max, Ultra | Step 2 above. Free works, but runs may reach its usage limit quickly |
| Team | Usually on already. If upload is missing, ask an owner |
| Enterprise | An owner must allow it first |

**For Team and Enterprise owners:** open **Organization settings > Plugins & skills**, then the **Policy** tab, and turn on code execution and skills. Some accounts show this section as **Library**. Members also need permission to add their own plugins.

The first time you click **Prepare brief**, Claude asks to run from the page. Allow it. Nobody else's permissions, settings or briefs come with this download.

## Demo and Live

The **Demo | Live** switch is at the top of every screen.

- **Demo** has an amber banner and invented founders, people, files and history. Edit and download anything.
- **Reset demo** restores the samples. It asks first.
- **Live** has a green line and holds your real work. Demo never changes it.

Text with a dotted line can be clicked. Point at an item, or press and hold on a touch screen, for a short description.

If you switch while a brief is being prepared, you choose whether to stop it. Your form is kept either way.

## Two ways to run a brief

| | In the workspace | In chat |
| --- | --- | --- |
| Start it | **New brief**, then **Prepare brief** | `Prep this founder: [name], [company website]` |
| Research | Reads your files, then uses web search results. Marked "Quick pass" | Opens sources and reads files in full |
| Best for | A fast first look, editing, tracking | The brief you rely on in the call |

![A finished brief](images/brief.png)

## Save to Google Drive (optional)

Downloads always work, so you can skip this.

1. In Claude, open **Plugins**, find **Google Drive**, connect it and sign in.
2. In the workspace, open **Settings** and click **Connect Google Drive**. Pick a folder or paste its link.
3. Turn on **Save reports after each run** if you want it. You can switch it off for one run in the form.

If Settings says **Not available**, the page cannot see a Drive connector on your account. Use **Download both** and drag the two files into Drive. This feature has been tested only against a stand-in for Google Drive, so check the first save yourself.

## Connect your other Artifacts

In Live, open **Connected Artifacts**, click **Add Artifact** and paste a link. The status says what works, from "Working: live link" to "Reference link only". More in the [integration guide](integration/INTEGRATION_GUIDE.md).

## Update

- **Already using an earlier version?** Follow [Upgrade your workspace](UPGRADE.md#upgrade-your-workspace). Your briefs stay in place.
- **Looking after this repository?** Follow [Update this repository](UPGRADE.md#update-this-repository). Its address does not change.

## Everything in this repository

| Open this | To |
| --- | --- |
| [Quick start](QUICK_START.md) | Learn it in ten minutes |
| [Guide](GUIDE.md) | Look up any screen |
| [Setup prompt](SETUP_PROMPT.md) | Copy the one-time prompt |
| [Troubleshooting](TROUBLESHOOTING.md) | Fix a problem |
| [Upgrade](UPGRADE.md) | Move from an earlier version |
| [Testing](TESTING.md) | Check it on your own account |
| [Test report](TEST_REPORT.md) | See what was tested and what was not |
| [Design note](DESIGN_NOTE.pdf) | Read one page on how it works and its limits |
| [Version history](CHANGELOG.md) | See what changed |
| [Word template](templates/Call_Brief_Template.docx?raw=true), [PDF template](templates/Call_Brief_Template.pdf?raw=true) and [comparison template](templates/Version_Comparison_Template.docx?raw=true) | See the report layouts |
| [Sample inputs](samples/inputs) and [sample reports](samples/outputs) | See invented examples and results |
| [Workspace page](founder-intelligence-agent/assets/workspace.html) and [its source](founder-intelligence-agent/src) | Read or edit the Artifact |
| [Skill folder](founder-intelligence-agent) | Read the instructions Claude follows |

Every example here is invented. Search results and wording vary between runs. The brief supports a decision. It does not replace diligence or legal and financial advice.

The PDF reports use a renamed subset of the Carlito font under the [SIL Open Font License](founder-intelligence-agent/scripts/FONT_LICENSE.txt). Icons follow [Lucide](https://lucide.dev) outlines (ISC licence).
