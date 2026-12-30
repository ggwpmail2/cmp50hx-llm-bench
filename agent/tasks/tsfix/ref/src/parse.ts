import type { User } from "./model.ts";

interface RawUser {
  id: number;
  name: string;
  email: string | null;
  created_at: string;
  role: string;
}

export function fromRaw(r: RawUser): User {
  return {
    id: r.id,
    firstName: r.name.split(" ")[0],
    lastName: r.name.split(" ").slice(1).join(" "),
    email: r.email ?? undefined,
    createdAt: new Date(r.created_at),
    role: r.role === "admin" ? "admin" : "member",
  };
}
