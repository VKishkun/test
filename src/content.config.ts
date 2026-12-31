import { defineCollection, reference } from "astro:content";
import { file, glob } from "astro/loaders";
import { z } from "astro/zod";

// Общая схема «статьи»: её используют и qa, и ss
const articleSchema = z.object({
  title: z.string(),
  browserTitle: z.string().trim().min(1).optional(),
  duplicateOf: z.string().optional(), // дубль: адрес основной страницы
  ann: z.string().optional(),
  created: z.coerce.date().optional(),
  authors: z
    .array(z.object({ name: z.string(), url: z.url().optional() }))
    .default([]),
  forumThread: z.number().int().positive().optional(),
  related: z
    .array(z.object({ title: z.string(), href: z.string() }))
    .default([]),
});

const qa = defineCollection({
  loader: glob({
    base: "./src/content/qa",
    pattern: "**/*.md",
    generateId: ({ entry }) => entry.replace(/\.md$/, ""),
  }),
  schema: articleSchema,
});

// Пункт каталога: либо наша статья из коллекции qa, либо произвольная ссылка
const catalogItem = z.union([
  z.object({
    slug: reference("qa"),
    title: z.string().optional(), // если подпись в каталоге отличается от заголовка статьи
    note: z.string().optional(), // например, «(Компьютерра, 749, 2008)»
  }),
  z.object({
    href: z.string(),
    title: z.string(),
    forumThread: z.number().int().positive().optional(),
    note: z.string().optional(),
  }),
]);

const qaCatalog = defineCollection({
  loader: file("./src/data/qa-catalog.yaml"),
  schema: z.object({
    groups: z.array(
      z.object({
        id: z.string(),
        title: z.string(),
        topics: z.array(
          z.object({
            id: z.string(), // якорь, например gis_raster
            title: z.string(),
            items: z.array(catalogItem),
          }),
        ),
      }),
    ),
  }),
});

// Спутники и сенсоры: src/content/ss/{index.md, sat/*.md, sensor/*.md}
const ss = defineCollection({
  loader: glob({
    base: "./src/content/ss",
    pattern: "**/*.md",
    generateId: ({ entry }) => entry.replace(/\.md$/, ""),
  }),
  schema: articleSchema,
});

// Страница вне статей: схема статьи плюс крошки после «Главная»
const pageSchema = articleSchema.extend({
  crumbs: z
    .array(z.object({ title: z.string(), href: z.string().optional() }))
    .default([]),
});

// Страницы меню и подвала: src/content/pages/*.md
const pages = defineCollection({
  loader: glob({
    base: "./src/content/pages",
    pattern: "**/*.md",
    generateId: ({ entry }) => entry.replace(/\.md$/, ""),
  }),
  schema: pageSchema,
});

// Проекты: src/content/projects/**/*.md
const projects = defineCollection({
  loader: glob({
    base: "./src/content/projects",
    pattern: "**/*.md",
    generateId: ({ entry }) => entry.replace(/\.md$/, ""),
  }),
  schema: pageSchema,
});

export const collections = { qa, qaCatalog, ss, pages, projects };
