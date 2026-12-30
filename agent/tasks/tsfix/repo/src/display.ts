import type { User } from "./model.ts";

export function displayName(u: User): string {
  return u.name.trim();
}

export function initials(u: User): string {
  return u.name
    .split(" ")
    .map((p) => p[0].toUpperCase())
    .join("");
}
