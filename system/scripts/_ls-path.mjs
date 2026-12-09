// List the files in a Frame.io folder by path: node system/scripts/_ls-path.mjs "SHOT IN ISRAEL/FINAL VIDEOS/FOR MONTANA TO REVIEW"
import { makeClient, resolveFolder, filesIn } from "./lib/frameio-deliver.mjs";
const client = makeClient();
const f = await resolveFolder(client, process.argv[2]);
const accountId = f.accountId ?? f.account_id ?? f.account?.id;
const folderId = f.folderId ?? f.id ?? f.folder?.id;
const files = await filesIn(client, accountId, folderId);
for (const x of files) console.log(`${((x.file_size ?? 0) / 1e6).toFixed(1)} MB  ${x.name}${process.env.IDS ? "  " + x.id : ""}`);
console.log(files.length, "files");
