// @ts-check
import { defineConfig } from "astro/config";
import { satteri } from "@astrojs/markdown-satteri";
import { wikiAnchors } from "./src/lib/wiki-anchors.mjs";
import sitemap from "@astrojs/sitemap";
import { readFileSync } from "node:fs";

// Сверяемся с уже собранными страницами, чтобы не вести второй список дублей.
/** @type {URL} */
let output;

// https://astro.build/config
export default defineConfig({
  site: "https://gis-lab.info",
  compressHTML: true,
  // Сохраняем двойные дефисы, кавычки и многоточия в технических текстах.
  markdown: {
    processor: satteri({
      features: { smartPunctuation: false },
      hastPlugins: [wikiAnchors],
    }),
  },
  integrations: [
    {
      name: "gis-lab-build-directory",
      hooks: {
        "astro:build:done": ({ dir }) => {
          output = dir;
        },
      },
    },
    sitemap({
      filter(page) {
        const { pathname } = new URL(page);
        const file = new URL(
          pathname.replace(/\/?$/, "/").slice(1) + "index.html",
          output,
        );
        const head = readFileSync(file, "utf8").split("</head>", 1)[0];
        const canonical = head.match(
          /<link rel="canonical" href="([^"]+)"/,
        )?.[1];
        return (
          canonical === page &&
          !head.includes('name="robots" content="noindex"')
        );
      },
    }),
  ],
});
