import type { User } from "./model.ts";
import { displayName } from "./display.ts";

export function byRegistration(users: User[]): User[] {
  return [...users].sort((a, b) => a.createdAt.getTime() - b.createdAt.getTime());
}

export function registeredIn(users: User[], year: number): User[] {
  return users.filter((u) => u.createdAt.getUTCFullYear() === year);
}

export function adminsReport(users: User[]): string {
  return byRegistration(users.filter((u) => u.role === "admin"))
    .map((u) => `${displayName(u)} (${u.createdAt.toISOString().slice(0, 10)})`)
    .join("\n");
}
