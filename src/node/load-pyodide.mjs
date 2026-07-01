import { readFile } from "node:fs/promises";
import { dirname, join } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { loadPyodide } from "pyodide";

const __dirname = dirname(fileURLToPath(import.meta.url));
const ROOT = join(__dirname, "..", "..");

const PYODIDE_PACKAGES = ["micropip", "pyodide-http"];

async function readProjectFile(relativePath) {
  return readFile(join(ROOT, relativePath), "utf8");
}

function wheelPaths() {
  return {
    stubs: join(ROOT, "dist", "pyodide_otel_stubs-0.1.0-py3-none-any.whl"),
    deepeval: join(ROOT, "dist", "deepeval-4.0.7-py3-none-any.whl"),
  };
}

export async function loadDeepEvalPyodide({ installWheels = true } = {}) {
  const pyodide = await loadPyodide();

  await pyodide.loadPackage(PYODIDE_PACKAGES);

  if (installWheels) {
    const wheels = wheelPaths();
    const stubsUrl = pathToFileURL(wheels.stubs).href;
    const deepevalUrl = pathToFileURL(wheels.deepeval).href;
    await pyodide.runPythonAsync(`
import micropip
await micropip.install(${JSON.stringify(stubsUrl)})
await micropip.install(${JSON.stringify(deepevalUrl)}, keep_going=True)
for pkg in ("pydantic-settings", "python-dotenv", "tenacity", "tabulate", "nest_asyncio", "typer"):
    try:
        await micropip.install(pkg)
    except Exception as exc:
        print(f"Warning: optional dependency install failed for {pkg}: {exc}")
import pyodide_http
pyodide_http.patch_all()
`);
  }

  const bootstrap = await readProjectFile("src/pyodide/bootstrap.py");
  await pyodide.runPythonAsync(bootstrap);

  return pyodide;
}

export { ROOT };
