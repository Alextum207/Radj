import type { ChatResponse } from "@/api/types";
import type { ProposalSet } from "@/lib/proposals";

const COLORS = ["var(--chart-1)", "var(--chart-2)", "var(--chart-3)", "var(--chart-4)", "var(--chart-5)"];
const clip = (s: string, n: number) => (s.length > n ? s.slice(0, n - 1) + "…" : s);

export function SolutionMap({ r, set, onOpen }: { r: ChatResponse; set: ProposalSet; onOpen: (id: string) => void }) {
  const bundles = [...new Set(r.citations.map((c) => c.bundle))];
  const color = (b: string) => COLORS[bundles.indexOf(b) % COLORS.length] ?? COLORS[0];
  const W = 960, rowH = 34;

  if (set.mode === "sections") {
    const L = set.items, R = r.citations;
    const H = Math.max(L.length, R.length) * rowH + 24;
    const ly = (i: number) => 12 + i * rowH + (H - 24 - L.length * rowH) / 2;
    const ry = (i: number) => 12 + i * rowH + (H - 24 - R.length * rowH) / 2;
    return (
      <svg viewBox={`0 0 ${W} ${H}`} className="w-full" role="img" aria-label="Lösungslandkarte">
        {L.map((p, i) => p.ids.map((id) => {
          const j = R.findIndex((c) => c.id === id);
          if (j < 0) return null;
          const y1 = ly(i) + 13, y2 = ry(j) + 13;
          return <path key={p.key + id} d={`M 370 ${y1} C 470 ${y1}, 490 ${y2}, 590 ${y2}`} fill="none" stroke={color(R[j]?.bundle ?? "")} strokeOpacity={0.6} strokeWidth={1.5} />;
        }))}
        {L.map((p, i) => (
          <g key={p.key} transform={`translate(10 ${ly(i)})`}>
            <rect width={360} height={26} rx={8} fill="var(--primary)" fillOpacity={0.15} stroke="var(--primary)" strokeOpacity={0.5} />
            <text x={10} y={17} fontSize={12} fill="var(--foreground)">{clip(p.title, 52)}</text>
          </g>
        ))}
        {R.map((c, j) => (
          <g key={c.id} transform={`translate(590 ${ry(j)})`} className="cursor-pointer" onClick={() => onOpen(c.id)} tabIndex={0} role="button" aria-label={c.title}
            onKeyDown={(e) => { if (e.key === "Enter" || e.key === " ") onOpen(c.id); }}>
            <rect width={360} height={26} rx={8} fill={color(c.bundle)} fillOpacity={0.18} stroke={color(c.bundle)} />
            <text x={10} y={17} fontSize={12} fill="var(--foreground)">{clip(c.title, 50)}</text>
          </g>
        ))}
      </svg>
    );
  }
  // b) question in the centre, bundles as groups with concept nodes
  const groups = bundles.map((b) => ({ b, items: r.citations.filter((c) => c.bundle === b) }));
  const colW = W / Math.max(1, groups.length);
  const maxN = Math.max(1, ...groups.map((g) => g.items.length));
  const H = 90 + maxN * rowH + 30;
  return (
    <svg viewBox={`0 0 ${W} ${H}`} className="w-full" role="img" aria-label="Lösungslandkarte">
      <g transform={`translate(${W / 2 - 230} 8)`}>
        <rect width={460} height={34} rx={17} fill="var(--primary)" fillOpacity={0.2} stroke="var(--primary)" />
        <text x={230} y={22} fontSize={12.5} textAnchor="middle" fill="var(--foreground)">{clip(r.question, 72)}</text>
      </g>
      {groups.map((g, gi) => {
        const x = gi * colW + 10;
        return (
          <g key={g.b}>
            <path d={`M ${W / 2} 42 C ${W / 2} 62, ${x + colW / 2 - 10} 56, ${x + colW / 2 - 10} 74`} fill="none" stroke={color(g.b)} strokeOpacity={0.6} />
            <rect x={x} y={74} width={colW - 20} height={g.items.length * rowH + 30} rx={12} fill={color(g.b)} fillOpacity={0.07} stroke={color(g.b)} strokeOpacity={0.5} />
            <text x={x + 10} y={92} fontSize={11} fontFamily="var(--font-mono)" fill="var(--muted-foreground)">{g.b}</text>
            {g.items.map((c, i) => (
              <g key={c.id} transform={`translate(${x + 8} ${100 + i * rowH})`} className="cursor-pointer" onClick={() => onOpen(c.id)} tabIndex={0} role="button" aria-label={c.title}
                onKeyDown={(e) => { if (e.key === "Enter" || e.key === " ") onOpen(c.id); }}>
                <rect width={colW - 36} height={26} rx={8} fill={color(g.b)} fillOpacity={0.2} stroke={color(g.b)} />
                <text x={8} y={17} fontSize={11.5} fill="var(--foreground)">{clip(c.title, Math.floor((colW - 50) / 6.5))}</text>
              </g>
            ))}
          </g>
        );
      })}
    </svg>
  );
}
