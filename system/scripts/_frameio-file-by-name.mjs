// Read-only: prints the id of a file with an exact name in a Frame.io folder path. node _frameio-file-by-name.mjs "<folder path>" "<name.mp4>"
import { makeClient, resolveFolder } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient();
const [path, name] = process.argv.slice(2);
const { accountId, folderId } = await resolveFolder(client, path);
let after, hits = [];
do {
  const r = await client.folders.index(accountId, folderId, after ? { after, page_size: 100 } : { page_size: 100 });
  const d = one(r); const items = Array.isArray(d) ? d : d?.data ?? [];
  hits.push(...items.filter((f) => f.name === name).map((f) => f.id));
  const nx = (r?.response?.links ?? r?.links)?.next; after = nx ? new URL(nx, "https://x").searchParams.get("after") : null;
} while (after);
console.log(hits.join(" "));
