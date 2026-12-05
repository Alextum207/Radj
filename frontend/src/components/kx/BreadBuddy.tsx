import { motion, useMotionValue, useSpring, AnimatePresence } from "framer-motion";
import { useEffect, useRef } from "react";

/** Kawaii-Brot, dessen Augen dem Mauszeiger folgen; `closed` schließt sie sanft. */
export function BreadBuddy({ closed, size = 132 }: { closed: boolean; size?: number }) {
  const ref = useRef<SVGSVGElement>(null);
  const tx = useMotionValue(0);
  const ty = useMotionValue(0);
  const x = useSpring(tx, { stiffness: 180, damping: 18, mass: 0.6 });
  const y = useSpring(ty, { stiffness: 180, damping: 18, mass: 0.6 });
  const tf = useMotionValue(0);
  const tg = useMotionValue(0);
  const tr = useMotionValue(0);
  const fx = useSpring(tf, { stiffness: 120, damping: 16 });
  const fy = useSpring(tg, { stiffness: 120, damping: 16 });
  const rot = useSpring(tr, { stiffness: 110, damping: 14 });

  useEffect(() => {
    const onMove = (e: PointerEvent) => {
      const el = ref.current;
      if (!el) return;
      const r = el.getBoundingClientRect();
      const dx = e.clientX - (r.left + r.width / 2);
      const dy = e.clientY - (r.top + r.height * 0.55);
      const d = Math.hypot(dx, dy) || 1;
      const m = Math.min(1, d / 260);
      const ux = dx / d, uy = dy / d;
      tx.set(ux * 7 * m);
      ty.set(uy * 7 * m);
      tf.set(ux * 9 * m);
      tg.set(uy * 6 * m);
      tr.set(Math.max(-1, Math.min(1, dx / 500)) * 9);
    };
    window.addEventListener("pointermove", onMove);
    return () => window.removeEventListener("pointermove", onMove);
  }, [tx, ty]);

  const eye = (cx: number) => (
    <g>
      <motion.g
        style={{ originX: `${cx}px`, originY: "118px" }}
        animate={{ scaleY: closed ? 0.06 : 1, opacity: closed ? 0 : 1 }}
        transition={{ type: "spring", stiffness: 320, damping: 24 }}
      >
        <ellipse cx={cx} cy={118} rx={18} ry={19} fill="#fff" stroke="#2a1208" strokeWidth={2} />
        <motion.g style={{ x, y }}>
          <circle cx={cx} cy={118} r={11} fill="#2a1208" />
          <circle cx={cx + 3.5} cy={113.5} r={4} fill="#fff" />
        </motion.g>
      </motion.g>
      <motion.path
        d={`M${cx - 14} 118 Q${cx} 130 ${cx + 14} 118`}
        stroke="#2a1208"
        strokeWidth={4.5}
        strokeLinecap="round"
        fill="none"
        initial={false}
        animate={{ pathLength: closed ? 1 : 0, opacity: closed ? 1 : 0 }}
        transition={{ duration: 0.28, ease: [0.22, 1, 0.36, 1] }}
      />
    </g>
  );

  return (
    <motion.svg
      ref={ref}
      viewBox="0 0 240 200"
      width={size}
      height={(size * 200) / 240}
      aria-hidden
      style={{ rotate: rot, originX: "50%", originY: "90%" }}
      animate={{ y: [0, -4, 0] }}
      transition={{ duration: 3.2, repeat: Infinity, ease: "easeInOut" }}
      className="drop-shadow-[0_10px_18px_rgba(200,110,30,0.28)]"
    >
      <defs>
        <radialGradient id="bb-crust" cx="45%" cy="30%" r="80%">
          <stop offset="0%" stopColor="#ffc46b" />
          <stop offset="60%" stopColor="#f2902c" />
          <stop offset="100%" stopColor="#c9611a" />
        </radialGradient>
        <radialGradient id="bb-face" cx="55%" cy="40%" r="70%">
          <stop offset="0%" stopColor="#fff1c9" />
          <stop offset="100%" stopColor="#fbcf86" />
        </radialGradient>
      </defs>
      <path
        d="M30 120 C10 70 50 30 110 28 C170 24 222 50 222 105 C222 140 216 172 196 180 C150 190 80 192 50 182 C26 174 20 150 30 120 Z"
        fill="url(#bb-crust)"
        stroke="#a8480f"
        strokeWidth={3}
      />
      <path
        d="M62 112 C62 84 100 74 140 74 C190 74 210 92 210 120 C210 150 204 172 188 176 C150 184 96 184 74 178 C60 172 60 140 62 112 Z"
        fill="url(#bb-face)"
      />
      <path d="M70 46 Q92 46 112 66" stroke="#ffe3a8" strokeWidth={7} strokeLinecap="round" fill="none" opacity={0.85} />
      <path d="M118 36 Q140 40 156 62" stroke="#ffe3a8" strokeWidth={7} strokeLinecap="round" fill="none" opacity={0.85} />
      <path d="M164 44 Q180 50 190 68" stroke="#ffe3a8" strokeWidth={6} strokeLinecap="round" fill="none" opacity={0.8} />
      <motion.g style={{ x: fx, y: fy }}>
      {eye(110)}
      {eye(170)}
      <path d="M127 140 Q133 151 140 141 Q147 151 153 140" stroke="#2a1208" strokeWidth={4} strokeLinecap="round" fill="none" />
      <ellipse cx={88} cy={148} rx={13} ry={8} fill="#ff8a8a" opacity={0.45} />
      <ellipse cx={192} cy={146} rx={11} ry={8} fill="#ff8a8a" opacity={0.45} />
      </motion.g>
      <AnimatePresence>
        {closed && (
          <motion.text
            x={206} y={66} fontSize={20} fill="#c9611a"
            initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0 }}
          >
            ♪
          </motion.text>
        )}
      </AnimatePresence>
    </motion.svg>
  );
}
