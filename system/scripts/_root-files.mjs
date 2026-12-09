// Read-only: files sitting at the root of THE SIDE QUESTER.
import { makeClient, filesIn } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient();
const a = (one(await client.accounts.index()) || [])[0]?.id;
const ps = one(await client.projects.accountProjectsIndex(a)); const p = (Array.isArray(ps) ? ps : ps.data).find((x) => /side quester/i.test(x.name));
for (const f of await filesIn(client, a, p.root_folder_id)) console.log(JSON.stringify({ id: f.id, name: f.name, size: f.file_size, status: f.status, created: f.created_at }));
