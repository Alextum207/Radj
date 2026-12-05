// Pure static SPA build for the Python backend: `bun run build:static` -> dist-static/ (copy to solution/web/).
// Relative asset paths (base "./"), no server functions, no SSR, no Nitro/Cloudflare target.
import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import tailwindcss from "@tailwindcss/vite";
import path from "node:path";
import fs from "node:fs";
import type { Plugin } from "vite";

// Lovable CDN pointers (src/assets/*.asset.json) do not resolve on the Python backend:
// bundle the local copy from spa/assets/<original_filename> instead.
function localAssets(): Plugin {
  return {
    name: "local-asset-pointers",
    enforce: "pre",
    async resolveId(source, importer) {
      if (!source.endsWith(".asset.json")) return null;
      const r = await this.resolve(source, importer, { skipSelf: true });
      return r ? "\0kx-asset:" + r.id + ".js" : null;
    },
    load(id) {
      if (!id.startsWith("\0kx-asset:")) return null;
      const meta = JSON.parse(fs.readFileSync(id.slice("\0kx-asset:".length, -3), "utf8")) as { original_filename: string };
      const file = path.resolve(__dirname, "spa/assets", meta.original_filename);
      return `import url from ${JSON.stringify(file)};\nexport default { url };`;
    },
  };
}

export default defineConfig({
  root: path.resolve(__dirname, "spa"),
  base: "./",
  publicDir: path.resolve(__dirname, "public"),
  plugins: [localAssets(), react(), tailwindcss()],
  resolve: { alias: { "@": path.resolve(__dirname, "src") } },
  build: { outDir: path.resolve(__dirname, "dist-static"), emptyOutDir: true },
});
