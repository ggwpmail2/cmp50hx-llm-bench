const U: Record<string, number> = { d: 86400, h: 3600, m: 60, s: 1 };
const ORDER = "dhms";

export function parseDuration(s: string): number {
  const t = s.trim().toLowerCase();
  if (/^\d+$/.test(t)) return Number(t);
  const parts = t.split(/\s*(?<=[dhms])\s*/).filter(Boolean);
  if (!parts.length) throw new RangeError("empty");
  let last = -1, total = 0;
  for (const part of parts) {
    const m = /^(\d+)([dhms])$/.exec(part);
    if (!m) throw new RangeError(part);
    const i = ORDER.indexOf(m[2]);
    if (i <= last) throw new RangeError("order");
    last = i;
    total += Number(m[1]) * U[m[2]];
  }
  return total;
}

export function formatDuration(sec: number): string {
  if (!Number.isInteger(sec) || sec < 0) throw new RangeError(String(sec));
  if (sec === 0) return "0s";
  const out: string[] = [];
  for (const u of ORDER) {
    const n = Math.floor(sec / U[u]);
    sec -= n * U[u];
    if (n) out.push(n + u);
  }
  return out.join(" ");
}
