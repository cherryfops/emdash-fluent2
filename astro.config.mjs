import node from "@astrojs/node";
import react from "@astrojs/react";
import { defineConfig } from "astro/config";
import emdash, { local } from "emdash/astro";
import { sqlite } from "emdash/db";
import { Features } from "lightningcss";

// Public origin used by Astro (sitemap, canonical URLs) and by EmDash (setup,
// passkeys, structured data). Set SITE_URL when building for a deployed host;
// EmDash uses the current loopback origin during development, including when
// Astro starts on a different port.
const siteUrl = process.env.SITE_URL;

export default defineConfig({
	site: siteUrl,
	output: "server",
	adapter: node({
		mode: "standalone",
	}),
	image: {
		layout: "constrained",
		responsiveStyles: true,
	},
	vite: {
		css: {
			// Keep light-dark() native so the theme switcher works. Lightning CSS
			// would otherwise rewrite it into prefers-color-scheme variables that
			// the :root.light / :root.dark rules cannot reach.
			lightningcss: { exclude: Features.LightDark },
		},
	},
	integrations: [
		react(),
		emdash({
			// EmDash's own canonical origin. Production setup refuses to run
			// without it, and passkeys derive their rpId from it. Astro's `site`
			// above only covers Astro-generated URLs; this covers the CMS.
			siteUrl,
			database: sqlite({ url: "file:./data.db" }),
			storage: local({
				directory: "./uploads",
				baseUrl: "/_emdash/api/media/file",
			}),
		}),
	],
	devToolbar: { enabled: false },
});
