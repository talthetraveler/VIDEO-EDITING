// Make sure "Template videos" exists inside THE SIDE QUESTER / Travel Videos edited by Tab (Tal, 2026-11-08:
// "maybe we can just make that a section in the frame IO, like template videos"). Creates a folder only; moves nothing.
import { makeClient, resolveFolder } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r;
const client = makeClient();
const d = await resolveFolder(client, ["Travel Videos edited by Tab"]);
console.log("parent:", d.trail.join(" / "));
const kids = one(await client.folders.list(d.accountId, d.folderId, { page_size: 100 })) ?? [];
const list = Array.isArray(kids) ? kids : [kids];
console.log("children:", list.map((k) => k.name).join(" | "));
let hit = list.find((k) => k.name?.trim().toLowerCase() === "template videos");
if (!hit) hit = one(await client.folders.create(d.accountId, d.folderId, { data: { name: "Template videos" } }));
console.log("Template videos:", hit.id);
