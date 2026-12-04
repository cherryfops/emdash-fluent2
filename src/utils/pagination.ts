import { InvalidCursorError } from "emdash";

export function isInvalidCursorError(error: Error | undefined) {
	// EmDash's live loader currently wraps cursor errors without preserving their type.
	return error instanceof InvalidCursorError ||
		error?.message.startsWith("Failed to load collection: Invalid pagination cursor:");
}
