import type { User } from "./model.ts";

export function displayName(u: User): string {
  return `${u.firstName} ${u.lastName}`.trim();
}

export function initials(u: User): string {
  return [u.firstName, u.lastName].map((p) => p[0].toUpperCase()).join("");
}
