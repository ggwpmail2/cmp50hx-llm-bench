import type { User } from "./model.ts";
import { displayName } from "./display.ts";

export function recipients(users: User[]): string[] {
  return users.flatMap((u) => (u.email ? [`${displayName(u)} <${u.email.toLowerCase()}>`] : []));
}
