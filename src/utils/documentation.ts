import { getEmDashCollection, type ContentEntry, type InferCollectionData } from "emdash";

type DocEntry = ContentEntry<InferCollectionData<"docs">>;

const sections = ["Foundations", "Components", "Guides"] as const;

export function groupDocumentation(entries: DocEntry[]) {
	return sections
		.map((section) => ({
			section,
			entries: entries.filter((entry) => entry.data.section === section),
		}))
		.filter((group) => group.entries.length > 0);
}

export async function getDocumentation() {
	const entries: DocEntry[] = [];
	const cacheHints = [];
	let cursor: string | undefined;

	do {
		const result = await getEmDashCollection("docs", {
			orderBy: { order: "asc" },
			limit: 50,
			cursor,
		});
		if (result.error) throw result.error;
		entries.push(...result.entries);
		cacheHints.push(result.cacheHint);
		cursor = result.nextCursor;
	} while (cursor);

	return { entries, cacheHints };
}
