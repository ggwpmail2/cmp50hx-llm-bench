import { test } from "node:test";
import assert from "node:assert/strict";
import { JobQueue } from "../src/queue.js";

test("exists", () => {
  assert.ok(new JobQueue());
});
