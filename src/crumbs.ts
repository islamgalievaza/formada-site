/** JSON-LD BreadcrumbList по тем же пунктам, что видны на странице. */
export const crumbsLd = (site: URL, items: { name: string; url?: string }[], current: string) => ({
  '@context': 'https://schema.org',
  '@type': 'BreadcrumbList',
  itemListElement: items.map((i, n) => ({
    '@type': 'ListItem',
    position: n + 1,
    name: i.name,
    item: new URL(i.url ?? current, site).href,
  })),
});
