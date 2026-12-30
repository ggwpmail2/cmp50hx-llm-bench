import { test } from "node:test";
import assert from "node:assert/strict";
import { fromRaw } from "../src/parse.ts";
import { displayName, initials } from "../src/display.ts";
import { recipients } from "../src/mailing.ts";
import { byRegistration, registeredIn, adminsReport } from "../src/report.ts";

const raw = [
  { id: 1, name: "Анна Петрова", email: "Anna@X.ru", created_at: "2024-03-01T10:00:00Z", role: "admin" },
  { id: 2, name: "Иван Сидоров", email: null, created_at: "2023-12-31T23:00:00Z", role: "admin" },
  { id: 3, name: "Пётр Иванов-Ким", email: "p@y.ru", created_at: "2025-01-15T00:00:00Z", role: "member" },
];
const users = raw.map(fromRaw);

test("parse", () => {
  const u = users[0];
  assert.equal(u.firstName, "Анна");
  assert.equal(u.lastName, "Петрова");
  assert.ok(u.createdAt instanceof Date);
  assert.equal(u.createdAt.toISOString(), "2024-03-01T10:00:00.000Z");
  assert.equal(users[1].email, undefined);
  assert.equal(users[2].lastName, "Иванов-Ким");
});
test("display", () => {
  assert.equal(displayName(users[0]), "Анна Петрова");
  assert.equal(initials(users[2]), "ПИ");
});
test("mailing", () => {
  assert.deepEqual(recipients(users), ["Анна Петрова <anna@x.ru>", "Пётр Иванов-Ким <p@y.ru>"]);
});
test("report", () => {
  assert.deepEqual(byRegistration(users).map((u) => u.id), [2, 1, 3]);
  assert.deepEqual(registeredIn(users, 2024).map((u) => u.id), [1]);
  assert.equal(adminsReport(users), "Иван Сидоров (2023-12-31)\nАнна Петрова (2024-03-01)");
});
