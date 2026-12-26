# Google Drive

Drive is optional. Downloads always work without it.

**From the workspace.** Settings can connect a folder when the person's Claude account has the Google Drive connector and this page may use it. The page then saves both reports itself, checks each one, and shows Saved, Failed or Skipped per format.

**From chat**, when the person asks you to save a brief:

1. Look for a connected Google Drive tool in this session. If there is none, say so, attach the Word file and the PDF, and explain the shortest route: connect Google Drive under Plugins in Claude and ask again, or drag the two files into Drive.
2. Use only the folder the person chose. Check that it opens before saving. Never change sharing.
3. Layout: `<chosen folder>/<Company>/<Founder>/`. Search for each folder before creating it, and for each file name before uploading, so a retry never makes a second copy. Turn off conversion to Google formats.
4. Save the Word file and the PDF only. Add source files, notes or the case record only if asked.
5. Read each file back. Report **Saved**, **Pending** or **Failed** for each format, with its link. If one failed, retry only that one. Then add `drive.items` to the workspace run record.
6. If access is declined or a connection can read but not upload, say so once, skip the upload and leave the downloads.
