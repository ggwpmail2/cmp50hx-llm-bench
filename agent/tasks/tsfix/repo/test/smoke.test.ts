import { test } from "node:test";
import assert from "node:assert/strict";
import { fromRaw } from "../src/parse.ts";
import { displayName } from "../src/display.ts";

test("display", () => {
  const u = fromRaw({ id: 1, name: "Анна Петрова", email: "A@x.ru", created_at: "2024-03-01T10:00:00Z", role: "admin" });
  assert.equal(displayName(u), "Анна Петрова");
});
