import { test } from "node:test";
import assert from "node:assert/strict";
import { JobQueue } from "../src/queue.js";

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

test("result and concurrency", async () => {
  const q = new JobQueue({ concurrency: 2 });
  let cur = 0, max = 0;
  const job = (v) => async () => { cur++; max = Math.max(max, cur); await sleep(20); cur--; return v; };
  const rs = await Promise.all([1, 2, 3, 4, 5].map((v) => q.add(job(v))));
  assert.deepEqual(rs, [1, 2, 3, 4, 5]);
  assert.equal(max, 2);
});

test("priority then fifo", async () => {
  const q = new JobQueue({ concurrency: 1 });
  const order = [];
  const mk = (n) => async () => { order.push(n); await sleep(5); };
  const ps = [q.add(mk("a")), q.add(mk("b"), { priority: 1 }), q.add(mk("c"), { priority: 5 }), q.add(mk("d"), { priority: 1 })];
  await Promise.all(ps);
  assert.deepEqual(order, ["a", "c", "b", "d"]);
});

test("retries with backoff then success", async () => {
  const q = new JobQueue({ retries: 3, backoffMs: 20 });
  const times = [];
  let n = 0;
  const t0 = Date.now();
  const r = await q.add(async () => { times.push(Date.now() - t0); if (++n < 3) throw new Error("x" + n); return "ok"; });
  assert.equal(r, "ok");
  assert.equal(n, 3);
  assert.ok(times[1] >= 18 && times[1] < 60, String(times));
  assert.ok(times[2] - times[1] >= 38, String(times));
});

test("rejects with last error", async () => {
  const q = new JobQueue({ retries: 2 });
  let n = 0;
  await assert.rejects(q.add(async () => { n++; throw new Error("e" + n); }), /e3/);
  assert.equal(n, 3);
});

test("backoff frees slot", async () => {
  const q = new JobQueue({ concurrency: 1, retries: 1, backoffMs: 100 });
  const order = [];
  let first = true;
  const a = q.add(async () => { order.push("a"); if (first) { first = false; throw new Error("x"); } });
  const b = q.add(async () => { order.push("b"); });
  await Promise.all([a, b]);
  assert.deepEqual(order, ["a", "b", "a"]);
});

test("timeout", async () => {
  const q = new JobQueue({ timeoutMs: 30, retries: 1 });
  let n = 0;
  await assert.rejects(q.add(async () => { n++; await sleep(200); }), (e) => e instanceof Error && e.message === "timeout");
  assert.equal(n, 2);
  const r = await q.add(async () => { await sleep(5); return 7; });
  assert.equal(r, 7);
});

test("onIdle and counters", async () => {
  const q = new JobQueue({ concurrency: 1, retries: 1, backoffMs: 30 });
  await q.onIdle();
  let done = 0, failedOnce = false;
  q.add(async () => { await sleep(10); done++; });
  q.add(async () => { if (!failedOnce) { failedOnce = true; throw new Error("x"); } done++; }).catch(() => {});
  q.add(async () => { await sleep(10); done++; });
  await sleep(1);
  assert.equal(q.running, 1);
  assert.equal(q.pending, 2);
  await q.onIdle();
  assert.equal(done, 3);
  assert.equal(q.running, 0);
  assert.equal(q.pending, 0);
});
