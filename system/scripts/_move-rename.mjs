// Moves one Frame.io file into a folder path and (optionally) renames it. node _move-rename.mjs <fileId> "<folder path>" ["<new name>"]
import { makeClient, resolveFolder } from "./lib/frameio-deliver.mjs"; import { appendFileSync } from "node:fs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient();
const acct = (one(await client.accounts.index()) || [])[0]?.id; const [id, path, name] = process.argv.slice(2);
const dest = await resolveFolder(client, path);
await client.files.move(acct, id, { data: { parent_id: dest.folderId } });
if (name) await client.files.update(acct, id, { data: { name } });
appendFileSync("A:/CLAUDE WORK/guide/_tidy-final.log", `${new Date().toISOString()} MOVE-RENAME ${id} -> ${path}${name ? " as " + name : ""}\n`);
console.log("moved", id, "->", dest.folderPath || path, name || "");
