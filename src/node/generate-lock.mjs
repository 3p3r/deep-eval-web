import { writeFile } from "node:fs/promises";
import { join } from "node:path";
import { loadDeepEvalPyodide, ROOT } from "./load-pyodide.mjs";

async function main() {
  console.log("Installing packages and generating pyodide-lock.json...");
  const pyodide = await loadDeepEvalPyodide();
  const micropip = pyodide.pyimport("micropip");
  const lockJson = micropip.freeze();
  const lockPath = join(ROOT, "pyodide-lock.json");
  await writeFile(lockPath, lockJson, "utf8");
  console.log(`Wrote ${lockPath}`);
}

main().catch((error) => {
  console.error(error);
  process.exit(1);
});
