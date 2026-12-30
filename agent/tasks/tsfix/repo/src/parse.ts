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
    name: r.name,
    email: r.email,
    createdAt: r.created_at,
    role: r.role === "admin" ? "admin" : "member",
  };
}
