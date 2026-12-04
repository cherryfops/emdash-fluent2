/**
 * Screenshot pass for local design review.
 *
 *   npm install --no-save --package-lock=false playwright
 *   npx playwright install chromium
 *   node tools/shots.mjs http://localhost:4321
 */
import assert from "node:assert/strict";
import { mkdir } from "node:fs/promises";
import { fileURLToPath } from "node:url";
import { chromium } from "playwright";

const base = new URL(process.argv[2] ?? "http://localhost:4321");
const out = new URL("../.shots/", import.meta.url);
await mkdir(out, { recursive: true });

const browser = await chromium.launch();

async function shot(path, name, width = 1440, height = 1000, scheme = "light") {
	const page = await browser.newPage({
		viewport: { width, height },
		deviceScaleFactor: 1,
		colorScheme: scheme,
	});
	const errors = [];
	page.on("console", (message) => {
		if (message.type() === "error") errors.push(message.text());
	});
	page.on("pageerror", (error) => errors.push(String(error)));
	const response = await page.goto(new URL(path, base).href);
	await page.evaluate(async () => { await document.fonts.ready; });
	await page.screenshot({
		path: fileURLToPath(new URL(`${name}.png`, out)),
		animations: "disabled",
	});
	const metrics = await page.evaluate(() => ({
		scrollWidth: document.documentElement.scrollWidth,
		clientWidth: document.documentElement.clientWidth,
		h1: document.querySelector("h1")?.textContent?.trim() ?? null,
		bg: getComputedStyle(document.body).backgroundColor,
		cards: document.querySelectorAll(".card, .feature-card").length,
	}));
	console.log(
		`${name}: ${response?.status()} h1=${JSON.stringify(metrics.h1)} cards=${metrics.cards} ` +
			`overflow=${metrics.scrollWidth - metrics.clientWidth} bg=${metrics.bg} errors=${errors.length}`,
	);
	await page.close();
	assert.equal(response?.status(), 200, path);
	assert.ok(metrics.h1, `${path} has no page heading`);
	assert.equal(metrics.scrollWidth, metrics.clientWidth, `${path} overflows at ${width}px`);
	assert.deepEqual(errors, [], `${path} reported browser errors`);
}

try {
	await shot("/", "home-1440");
	await shot("/", "home-390", 390, 844);
	await shot("/", "home-dark-1440", 1440, 1000, "dark");
	await shot("/posts", "posts-1440");
	await shot("/docs", "docs-1440");
	await shot("/docs/design-tokens", "doc-1440");
	await shot("/posts/why-fluent-2-still-sets-the-bar", "post-1440");
	await shot("/posts/why-fluent-2-still-sets-the-bar", "post-390", 390, 844);
	await shot("/search?q=typography", "search-1440");
} finally {
	await browser.close();
}
