import type { APIRoute } from "astro";
import { getEmDashCollection, getSiteSettingsWithCacheHint } from "emdash";

import { getSiteLocale } from "../utils/locale";
import { resolveBlogSiteIdentity } from "../utils/site-identity";

export const GET: APIRoute = async ({ site, url, locals, cache }) => {
	const [settings, { entries: posts, error, cacheHint }] = await Promise.all([
		getSiteSettingsWithCacheHint(),
		getEmDashCollection("posts", { orderBy: { published_at: "desc" }, limit: 20 }),
	]);
	if (error) throw error;
	if (cache?.enabled) {
		cache.set(settings.cacheHint);
		cache.set(cacheHint);
	}
	const siteUrl = new URL(settings.data?.url || site?.origin || url.origin);
	const { siteTitle, siteTagline } = resolveBlogSiteIdentity(settings.data);

	const items = posts
		.map((post) => {
			if (!post.data.publishedAt) return null;
			const pubDate = post.data.publishedAt.toUTCString();

			const postUrl = escapeXml(new URL(`/posts/${post.id}`, siteUrl).href);
			const title = escapeXml(post.data.title || "Untitled");
			const description = escapeXml(post.data.excerpt || "");

			return `    <item>
      <title>${title}</title>
      <link>${postUrl}</link>
      <guid isPermaLink="true">${postUrl}</guid>
      <pubDate>${pubDate}</pubDate>
      <description>${description}</description>
    </item>`;
		})
		.filter(Boolean)
		.join("\n");

	const rss = `<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>${escapeXml(siteTitle)}</title>
    <description>${escapeXml(siteTagline)}</description>
    <link>${escapeXml(siteUrl.href)}</link>
    <atom:link href="${escapeXml(new URL("/rss.xml", siteUrl).href)}" rel="self" type="application/rss+xml"/>
    <language>${getSiteLocale() ?? "en-us"}</language>
    <lastBuildDate>${new Date().toUTCString()}</lastBuildDate>
${items}
  </channel>
</rss>`;

	return new Response(rss, {
		headers: {
			"Content-Type": "application/rss+xml; charset=utf-8",
			"Cache-Control": locals.user || url.searchParams.has("_preview")
				? "private, no-store"
				: "public, max-age=3600",
		},
	});
};

// XML 1.0 rejects these characters even when they are escaped.
const INVALID_XML_CHARACTERS = /[\u0000-\u0008\u000B\u000C\u000E-\u001F\uD800-\uDFFF\uFFFE\uFFFF]/gu;
const XML_ESCAPE_PATTERNS = [
	[/&/g, "&amp;"],
	[/</g, "&lt;"],
	[/>/g, "&gt;"],
	[/"/g, "&quot;"],
	[/'/g, "&apos;"],
] as const;

function escapeXml(str: string): string {
	let result = str.replace(INVALID_XML_CHARACTERS, "\uFFFD");
	for (const [pattern, replacement] of XML_ESCAPE_PATTERNS) {
		result = result.replace(pattern, replacement);
	}
	return result;
}
