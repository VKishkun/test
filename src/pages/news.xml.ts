import rss from "@astrojs/rss";
import type { APIContext } from "astro";
import { recentArticles } from "@/lib/recent";

// Лента по прежнему адресу https://gis-lab.info/news.xml
export async function GET(context: APIContext) {
  const articles = await recentArticles(20);
  return rss({
    title: "GIS-Lab: новые статьи",
    description:
      "Географические информационные системы и дистанционное зондирование",
    site: context.site!,
    items: articles.map((article) => ({
      title: article.data.title,
      description: article.data.ann,
      pubDate: article.data.created,
      link: `/qa/${article.id}/`,
    })),
    customData: "<language>ru</language>",
  });
}
