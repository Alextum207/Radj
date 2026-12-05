import { useEffect, useRef, useState } from "react";

export function useCountUp(target: number, ms = 600) {
  const [v, setV] = useState(target);
  const from = useRef(target);
  useEffect(() => {
    const start = performance.now();
    const a = from.current;
    let raf = 0;
    const step = (t: number) => {
      const k = Math.min(1, (t - start) / ms);
      const e = 1 - Math.pow(1 - k, 3);
      setV(a + (target - a) * e);
      if (k < 1) raf = requestAnimationFrame(step);
      else from.current = target;
    };
    raf = requestAnimationFrame(step);
    return () => cancelAnimationFrame(raf);
  }, [target, ms]);
  return v;
}

export function CountUp({ value, format, fromZero }: { value: number; format: (n: number) => string; fromZero?: boolean }) {
  const [t, setT] = useState(fromZero ? 0 : value);
  useEffect(() => setT(value), [value]);
  const v = useCountUp(t);
  return <>{format(v)}</>;
}
