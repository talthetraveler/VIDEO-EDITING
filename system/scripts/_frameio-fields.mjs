// Read-only: lists the account's metadata field definitions (Status, Rating ...) and one file's metadata.
import { makeClient } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient();
const acct = (one(await client.accounts.index()) || [])[0]?.id;
const defs = one(await client.metadataFields.metadataFieldDefinitionsIndex(acct));
for (const d of (Array.isArray(defs) ? defs : defs?.data ?? [])) console.log(JSON.stringify({ id: d.id, name: d.name, type: d.field_type ?? d.type, options: (d.field_configuration?.options ?? d.options ?? []).map((o) => o.display_name ?? o.name ?? o) }).slice(0, 300));
if (process.argv[2]) { const m = one(await client.metadata.show(acct, process.argv[2])); console.log(JSON.stringify((m.metadata || []).filter((x) => ["Rating", "Notes", "Status"].includes(x.field_definition_name)))); }
