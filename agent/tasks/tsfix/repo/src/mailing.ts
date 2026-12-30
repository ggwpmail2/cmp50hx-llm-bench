import type { User } from "./model.ts";
import { displayName } from "./display.ts";

export function recipients(users: User[]): string[] {
  return users.map((u) => `${displayName(u)} <${u.email.toLowerCase()}>`);
}
