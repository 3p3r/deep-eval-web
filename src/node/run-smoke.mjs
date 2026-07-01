import { readFile } from "node:fs/promises";
import { join } from "node:path";
import { loadDeepEvalPyodide, ROOT } from "./load-pyodide.mjs";

async function main() {
  console.log("Loading Pyodide and installing deepeval wheels...");
  const pyodide = await loadDeepEvalPyodide();

  const smokeEvalSource = await readFile(
    join(ROOT, "src/pyodide/smoke_eval.py"),
    "utf8",
  );
  await pyodide.runPythonAsync(smokeEvalSource);

  console.log("Running end-to-end evaluate() smoke test...");
  const summaryJson = await pyodide.runPythonAsync("main()");
  const summary = JSON.parse(summaryJson);

  console.log("deepeval import: OK");
  console.log(`deepeval version: ${summary.deepeval_version}`);
  console.log(`model: ${summary.model}`);
  console.log(`base_url: ${summary.base_url}`);
  console.log(`metric: ${summary.metric_name}`);
  console.log(`score: ${summary.score}`);
  console.log(`pass: ${summary.success}`);
  if (summary.reason) {
    console.log(`reason: ${summary.reason}`);
  }

  console.log("\nSmoke test completed: deepeval evaluate() ran successfully in Pyodide.");
}

main().catch((error) => {
  console.error(error);
  process.exit(1);
});
