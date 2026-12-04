#!/usr/bin/env node
/**
 * Measure every text/background pair the templates use, in both schemes.
 *
 * Reads the token declarations from src/styles/fluent.css so the numbers cannot
 * drift from the CSS. Exits non-zero when a pair falls below its threshold.
 *
 *   node tools/check-contrast.mjs
 */

import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const css = readFileSync(join(root, "src/styles/fluent.css"), "utf8");

const TOKENS = new Map();

for (const match of css.matchAll(
	/--([a-z0-9-]+):\s*light-dark\(\s*(#[0-9a-fA-F]{6})\s*,\s*(#[0-9a-fA-F]{6})\s*\)/g,
)) {
	TOKENS.set(match[1], { light: match[2], dark: match[3] });
}

for (const match of css.matchAll(/--([a-z0-9-]+):\s*(#[0-9a-fA-F]{6});/g)) {
	if (!TOKENS.has(match[1])) {
		TOKENS.set(match[1], { light: match[2], dark: match[2] });
	}
}

function token(name) {
	const value = TOKENS.get(`fl-${name}`);
	if (!value) throw new Error(`Unknown token: --${name}`);
	return value;
}

function channel(value) {
	const c = value / 255;
	return c <= 0.03928 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4;
}

function luminance(hex) {
	const value = hex.replace("#", "");
	const r = Number.parseInt(value.slice(0, 2), 16);
	const g = Number.parseInt(value.slice(2, 4), 16);
	const b = Number.parseInt(value.slice(4, 6), 16);
	return 0.2126 * channel(r) + 0.7152 * channel(g) + 0.0722 * channel(b);
}

function ratio(a, b) {
	const [high, low] = [luminance(a), luminance(b)].sort((x, y) => y - x);
	return (high + 0.05) / (low + 0.05);
}

const PAIRS = [
	// [foreground, background, minimum, label]
	["color-neutral-fg-1", "color-neutral-bg-3", 7, "body text on canvas"],
	["color-neutral-fg-2", "color-neutral-bg-3", 7, "secondary text on canvas"],
	["color-neutral-fg-3", "color-neutral-bg-3", 4.5, "muted text on canvas"],
	["color-neutral-fg-1", "color-neutral-bg-1", 7, "body text on card"],
	["color-neutral-fg-3", "color-neutral-bg-1", 4.5, "muted text on card"],
	["color-neutral-fg-2", "color-neutral-bg-2", 7, "secondary text on alt band"],
	["color-brand-fg-link", "color-neutral-bg-1", 4.5, "link on card"],
	["color-brand-fg-link", "color-neutral-bg-3", 4.5, "link on canvas"],
	["color-neutral-fg-on-brand", "color-brand-bg", 4.5, "button label on brand"],
	["color-brand-fg-1", "color-brand-bg-subtle", 4.5, "brand text on brand tint"],
	["color-status-danger-fg", "color-status-danger-bg", 4.5, "danger callout"],
	["color-status-success-fg", "color-status-success-bg", 4.5, "success callout"],
	["color-status-warning-fg", "color-status-warning-bg", 4.5, "warning callout"],
	["color-status-info-fg", "color-status-info-bg", 4.5, "info callout"],
];

let failures = 0;
let checks = 0;

for (const scheme of ["light", "dark"]) {
	console.log(`\n${scheme.toUpperCase()}`);
	for (const [fgName, bgName, minimum, label] of PAIRS) {
		const fg = token(fgName)[scheme];
		const bg = token(bgName)[scheme];
		const value = ratio(fg, bg);
		const pass = value >= minimum;
		checks += 1;
		if (!pass) failures += 1;
		console.log(
			`${pass ? "PASS" : "FAIL"}  ${value.toFixed(2).padStart(5)}:1  ` +
				`${label}  (${fg} on ${bg}, min ${minimum})`,
		);
	}
}

console.log(`\n${checks - failures}/${checks} pairs pass`);

if (failures > 0) {
	console.error(`\n${failures} contrast pair(s) below threshold`);
	process.exit(1);
}
