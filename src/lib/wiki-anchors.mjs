// MediaWiki used a second, byte-encoded fragment for headings in Cyrillic.
// Keep the readable ID in Markdown and emit its historical alias at build time.
export function wikiFragment(id) {
  return encodeURIComponent(id)
    .replace(
      /[!'()*~]/g,
      (c) => "%" + c.charCodeAt(0).toString(16).toUpperCase(),
    )
    .replaceAll("%", ".");
}

export const wikiAnchors = {
  name: "gis-lab-wiki-anchors",
  element: {
    filter: ["h2", "h3", "h4", "h5", "h6"],
    visit(node, ctx) {
      const first = node.children[0];
      if (first?.type !== "raw") return;
      const id = /^<a id="([^"&]+)">$/.exec(first.value)?.[1];
      if (!id || !/[^\x00-\x7F]/.test(id)) return;
      ctx.prependChild(node, {
        type: "element",
        tagName: "span",
        properties: { id: wikiFragment(id) },
        children: [],
      });
    },
  },
};
