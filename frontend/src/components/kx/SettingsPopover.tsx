import { useState } from "react";
import { Settings } from "lucide-react";
import { Popover, PopoverContent, PopoverTrigger } from "@/components/ui/popover";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { BASE_URL, PRICE_PER_1M_TOKENS_USD, getBaseUrl, setBaseUrl, setPrice } from "@/config";
import { useSession } from "@/lib/session";

export function SettingsPopover() {
  const { price, setPriceState } = useSession();
  const [url, setUrl] = useState("");
  const [p, setP] = useState("");
  return (
    <Popover onOpenChange={(o) => { if (o) { setUrl(getBaseUrl()); setP(String(price)); } }}>
      <PopoverTrigger asChild>
        <Button variant="ghost" size="icon" aria-label="Einstellungen"><Settings className="size-4" /></Button>
      </PopoverTrigger>
      <PopoverContent className="w-80 space-y-4 bg-popover/95 backdrop-blur-xl">
        <div className="space-y-1.5">
          <Label htmlFor="kx-base">Backend-Adresse</Label>
          <Input id="kx-base" value={url} placeholder="(gleicher Origin)" onChange={(e) => setUrl(e.target.value)} />
          <p className="text-xs text-muted-foreground">Standard: {BASE_URL || "gleicher Origin"}</p>
        </div>
        <div className="space-y-1.5">
          <Label htmlFor="kx-price">Preis pro 1 Mio. Tokens (USD)</Label>
          <Input id="kx-price" type="number" min={0} step="0.1" value={p} onChange={(e) => setP(e.target.value)} />
          <p className="text-xs text-muted-foreground">Standard: {PRICE_PER_1M_TOKENS_USD}</p>
        </div>
        <div className="flex justify-between gap-2">
          <Button variant="ghost" size="sm" onClick={() => { setBaseUrl(null); setPrice(null); setUrl(BASE_URL); setP(String(PRICE_PER_1M_TOKENS_USD)); setPriceState(PRICE_PER_1M_TOKENS_USD); }}>Zurücksetzen</Button>
          <Button size="sm" onClick={() => {
            setBaseUrl(url.trim().replace(/\/$/, ""));
            const n = Number(p);
            if (Number.isFinite(n) && n >= 0) { setPrice(n); setPriceState(n); }
          }}>Speichern</Button>
        </div>
      </PopoverContent>
    </Popover>
  );
}
