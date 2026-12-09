import { registerRoot } from "remotion";
import { PaperRoot } from "./Root";

// Separate entry point on purpose: render with --public-dir pointing at a small
// folder, so the bundle does not copy the 5 GB public/ (CLAUDE.md section 7).
registerRoot(PaperRoot);
