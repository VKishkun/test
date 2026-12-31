import { getCollection } from "astro:content";

// Последние статьи по дате создания; переводы (-eng, -esp) не дублируем
export async function recentArticles(limit: number) {
  const articles = await getCollection(
    "qa",
    ({ id, data }) =>
      data.created !== undefined &&
      !data.duplicateOf &&
      !/-(eng|esp)$/.test(id),
  );
  return articles
    .sort(
      (a, b) =>
        b.data.created!.getTime() - a.data.created!.getTime() ||
        a.id.localeCompare(b.id),
    )
    .slice(0, limit);
}
