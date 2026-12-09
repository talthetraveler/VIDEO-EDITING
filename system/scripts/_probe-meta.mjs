import { makeClient } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient();
const acct = (one(await client.accounts.index()) || [])[0]?.id;
for (const inc of [undefined, "media_links.thumbnail", "metadata"]) { try { const f = one(await client.files.show(acct, process.argv[2], inc ? { include: inc } : {})); console.log(inc, JSON.stringify(f).slice(0, 900)); } catch (e) { console.log(inc, "ERR", e.message.slice(0, 200)); } }
try { const m = one(await client.metadata.show(acct, process.argv[2])); console.log("META", JSON.stringify(m).slice(0, 1500)); } catch (e) { console.log("meta ERR", e.message.slice(0, 200)); }
