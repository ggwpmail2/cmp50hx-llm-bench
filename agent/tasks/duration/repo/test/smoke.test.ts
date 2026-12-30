import { test } from "node:test";
import assert from "node:assert/strict";
import { parseDuration } from "../src/duration.ts";

test("smoke", () => {
  assert.equal(parseDuration("1h"), 3600);
});
