import { test } from "node:test";
import assert from "node:assert/strict";
import { parseDuration as p, formatDuration as f } from "../src/duration.ts";

test("parse ok", () => {
  assert.equal(p("1h30m"), 5400);
  assert.equal(p("2d4h"), 187200);
  assert.equal(p("1h 30m 5s"), 5405);
  assert.equal(p("1H"), 3600);
  assert.equal(p("90"), 90);
  assert.equal(p("0s"), 0);
  assert.equal(p("45m"), 2700);
});
test("parse bad", () => {
  for (const s of ["", "1x", "h", "30m1h", "1h30", "1.5h", "1h1h", "-5s", " "]) {
    assert.throws(() => p(s), RangeError, s);
  }
});
test("format", () => {
  assert.equal(f(5400), "1h 30m");
  assert.equal(f(90061), "1d 1h 1m 1s");
  assert.equal(f(0), "0s");
  assert.equal(f(59), "59s");
  assert.equal(f(86400), "1d");
  assert.throws(() => f(-1), RangeError);
  assert.throws(() => f(1.5), RangeError);
});
test("roundtrip", () => {
  for (const n of [1, 61, 3599, 3600, 90061, 1000000]) assert.equal(p(f(n)), n);
});
