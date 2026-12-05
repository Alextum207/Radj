import { useState } from "react";
import { Settings } from "lucide-react";
import { Popover, PopoverContent, PopoverTrigger } from "@/components/ui/popover";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { BASE_URL, getBaseUrl, setBaseUrl } from "@/config";

export function SettingsPopover() {
  const [url, setUrl] = useState("");
  return (
    <Popover onOpenChange={(o) => { if (o) setUrl(getBaseUrl()); }}>
      <PopoverTrigger asChild>
        <Button variant="ghost" size="icon" aria-label="Einstellungen"><Settings className="size-4" /></Button>
      </PopoverTrigger>
      <PopoverContent className="w-80 space-y-4 bg-popover/95 backdrop-blur-xl">
        <div className="space-y-1.5">
          <Label htmlFor="kx-base">Backend-Adresse</Label>
          <Input id="kx-base" value={url} placeholder="http://127.0.0.1:8000" onChange={(e) => setUrl(e.target.value)} />
          <p className="text-xs text-muted-foreground">Standard: {BASE_URL || "gleicher Origin"} (VITE_API_BASE_URL)</p>
        </div>
        <div className="flex justify-between gap-2">
          <Button variant="ghost" size="sm" onClick={() => { setBaseUrl(null); setUrl(BASE_URL); }}>Zurücksetzen</Button>
          <Button size="sm" onClick={() => setBaseUrl(url.trim().replace(/\/$/, ""))}>Speichern</Button>
        </div>
      </PopoverContent>
    </Popover>
  );
}
