"""
Terminal Pack v3.0 builder.

Run it with:   python build_pack.py
It writes Terminal.mcpack next to this file. Double-click the .mcpack to import it,
then activate "Terminal Pack" as a BEHAVIOR PACK on your world.

Before importing v3: delete the old Terminal Pack from the world (World > Behavior Packs)
and from Storage > Behavior Packs, so Minecraft does not keep using the old copy.

Text files live in FILES; the two house structures are embedded compressed in BINARY.
"""
import os
import zipfile
import zlib
import base64

FILES = {}
BINARY = {}
FILES['manifest.json'] = r"""{
  "format_version": 2,
  "header": {
    "name": "Terminal Pack",
    "description": "Custom In-Game Terminal System v2",
    "uuid": "777a7890-e89b-12d3-a456-426614177777",
    "version": [3, 0, 0],
    "min_engine_version": [1, 21, 0]
  },
  "modules": [
    { "type": "data", "uuid": "888a0123-e89b-12d3-a456-426614178888", "version": [3, 0, 0] },
    { "type": "script", "language": "javascript", "uuid": "999a4567-e89b-12d3-a456-426614179999", "entry": "scripts/main.js", "version": [3, 0, 0] }
  ],
  "dependencies": [
    { "module_name": "@minecraft/server", "version": "1.10.0" },
    { "module_name": "@minecraft/server-ui", "version": "1.3.0" }
  ]
}
"""
FILES['items/terminal.json'] = r"""{
  "format_version": "1.20.50",
  "minecraft:item": {
    "description": { "identifier": "custom:terminal", "menu_category": { "category": "items" } },
    "components": {
      "minecraft:display_name": { "value": "§bTerminal" },
      "minecraft:max_stack_size": 1,
      "minecraft:hand_equipped": true
    }
  }
}
"""
FILES['recipes/dirt_to_terminal.json'] = r"""{
  "format_version": "1.12.0",
  "minecraft:recipe_shapeless": {
    "description": { "identifier": "custom:dirt_to_terminal" },
    "tags": ["crafting_table"],
    "ingredients": [ { "item": "minecraft:dirt" } ],
    "result": { "item": "custom:terminal", "count": 1 }
  }
}
"""
FILES['functions/enchant_all.mcfunction'] = r"""# enchant_all: List 1 on the held item of the nearest player (run it next to you, or from a command block)
enchant @p unbreaking 3
enchant @p sharpness 5
enchant @p protection 4
enchant @p fortune 3
enchant @p infinity 1
enchant @p depth_strider 3
enchant @p loyalty 3
enchant @p channeling 1
enchant @p density 5
enchant @p efficiency 5
enchant @p looting 3
enchant @p fire_aspect 2
enchant @p knockback 2
enchant @p power 5
enchant @p flame 1
enchant @p punch 2
enchant @p quick_charge 3
enchant @p multishot 1
enchant @p piercing 4
enchant @p impaling 5
enchant @p wind_burst 3
enchant @p luck_of_the_sea 3
enchant @p lure 3
enchant @p respiration 3
enchant @p aqua_affinity 1
enchant @p feather_falling 4
enchant @p swift_sneak 3
enchant @p soul_speed 3
enchant @p thorns 3
"""
FILES['functions/enchant_alt.mcfunction'] = r"""# Alt set: lists 2, 1, 3
enchant @p mending 1
enchant @p silk_touch 1
enchant @p riptide 3
enchant @p fire_protection 4
enchant @p blast_protection 4
enchant @p projectile_protection 4
enchant @p breach 4
enchant @p frost_walker 2
enchant @p smite 5
enchant @p unbreaking 3
enchant @p sharpness 5
enchant @p protection 4
enchant @p fortune 3
enchant @p infinity 1
enchant @p depth_strider 3
enchant @p loyalty 3
enchant @p channeling 1
enchant @p density 5
enchant @p efficiency 5
enchant @p looting 3
enchant @p fire_aspect 2
enchant @p knockback 2
enchant @p power 5
enchant @p flame 1
enchant @p punch 2
enchant @p quick_charge 3
enchant @p multishot 1
enchant @p piercing 4
enchant @p impaling 5
enchant @p wind_burst 3
enchant @p luck_of_the_sea 3
enchant @p lure 3
enchant @p respiration 3
enchant @p aqua_affinity 1
enchant @p feather_falling 4
enchant @p swift_sneak 3
enchant @p soul_speed 3
enchant @p thorns 3
enchant @p bane_of_arthropods 5
"""
FILES['functions/enchant_bane.mcfunction'] = r"""# Bane set: lists 3, 1, 2
enchant @p bane_of_arthropods 5
enchant @p unbreaking 3
enchant @p sharpness 5
enchant @p protection 4
enchant @p fortune 3
enchant @p infinity 1
enchant @p depth_strider 3
enchant @p loyalty 3
enchant @p channeling 1
enchant @p density 5
enchant @p efficiency 5
enchant @p looting 3
enchant @p fire_aspect 2
enchant @p knockback 2
enchant @p power 5
enchant @p flame 1
enchant @p punch 2
enchant @p quick_charge 3
enchant @p multishot 1
enchant @p piercing 4
enchant @p impaling 5
enchant @p wind_burst 3
enchant @p luck_of_the_sea 3
enchant @p lure 3
enchant @p respiration 3
enchant @p aqua_affinity 1
enchant @p feather_falling 4
enchant @p swift_sneak 3
enchant @p soul_speed 3
enchant @p thorns 3
enchant @p mending 1
enchant @p silk_touch 1
enchant @p riptide 3
enchant @p fire_protection 4
enchant @p blast_protection 4
enchant @p projectile_protection 4
enchant @p breach 4
enchant @p frost_walker 2
enchant @p smite 5
"""
FILES['functions/enchant_main.mcfunction'] = r"""# Main chain: lists 1, 2, 3
enchant @p unbreaking 3
enchant @p sharpness 5
enchant @p protection 4
enchant @p fortune 3
enchant @p infinity 1
enchant @p depth_strider 3
enchant @p loyalty 3
enchant @p channeling 1
enchant @p density 5
enchant @p efficiency 5
enchant @p looting 3
enchant @p fire_aspect 2
enchant @p knockback 2
enchant @p power 5
enchant @p flame 1
enchant @p punch 2
enchant @p quick_charge 3
enchant @p multishot 1
enchant @p piercing 4
enchant @p impaling 5
enchant @p wind_burst 3
enchant @p luck_of_the_sea 3
enchant @p lure 3
enchant @p respiration 3
enchant @p aqua_affinity 1
enchant @p feather_falling 4
enchant @p swift_sneak 3
enchant @p soul_speed 3
enchant @p thorns 3
enchant @p mending 1
enchant @p silk_touch 1
enchant @p riptide 3
enchant @p fire_protection 4
enchant @p blast_protection 4
enchant @p projectile_protection 4
enchant @p breach 4
enchant @p frost_walker 2
enchant @p smite 5
enchant @p bane_of_arthropods 5
"""
FILES['scripts/auto.js'] = r"""// Terminal - Protection & Automation: retained effects, creative kit, keep on death / on use, auto-repair,
// junk-drop filter, deadly aura, armor that hides while you are invisible.
// Performance rule: ONE shared loop, and every feature does nothing (not even a scan) unless somebody has it switched on.
import {
  world, system, mc, st, say, notify, bar, getJSON, setJSON, runPlain, effCmds, short, norm, enchantStack, inventoryOf, equipItem,
  toInventory, targetsOf, isAuthorized,
} from "./lib.js";
import { EFFECTS_GOOD, LIST1, LIST2, LIST3 } from "./data.js";
import { M, P, T, num, txt, dd } from "./forms.js";

export const TERM = "custom:terminal";
export const KIT_LORE = "§8Creative Kit";
const EQ = ["Head", "Chest", "Legs", "Feet", "Offhand"];
const BOSSES = ["ender_dragon", "wither", "warden", "elder_guardian"];
export const JUNK_DEFAULT = ["rotten_flesh", "bone", "spider_eye", "string", "gunpowder", "arrow", "poisonous_potato", "fermented_spider_eye", "iron_nugget", "carrot", "potato", "glass_bottle", "stick", "sugar", "glowstone_dust", "redstone"];

// ---------- per-player flags (saved in the world) ----------
const KEY = "term_auto";
let cache = null;
const all = () => (cache || (cache = getJSON(KEY, {})));
export const flags = (p) => { const a = all(); return a[p.name] || (a[p.name] = {}); };
export function setFlag(p, k, v) { flags(p)[k] = v; setJSON(KEY, all()); recount(); }
let ANY = false;
const ON = (f) => !!(f.fx || f.repair || f.junk || f.aura || (f.kd && f.kd !== "off") || (f.ku && f.ku !== "off"));
function recount() { ANY = Object.values(all()).some(ON); }
recount();
const subj = (p) => targetsOf(p)[0] || p;

// ---------- item helpers ----------
const cont = (p) => inventoryOf(p);
const eq = (p) => p.getComponent("minecraft:equippable");
export const isKit = (it) => { try { return it.getLore().includes(KIT_LORE); } catch (e) { return false; } };
const dura = (it) => { try { return it.getComponent("minecraft:durability"); } catch (e) { return null; } };
const damageOf = (it) => { const d = it && dura(it); return d ? d.damage : 0; };
const eligible = (mode, sel, it, forDeath) => {
  if (!it) return false;
  if (mode === "all") return true;
  if (mode === "term") return it.typeId === TERM;
  if (mode === "kit") return isKit(it) || (forDeath && it.typeId === TERM);
  if (mode === "sel") return (sel || []).includes(short(it.typeId));
  return false;
};

// ---------- creative kit ----------
const MAIN_FLAT = () => [...LIST1, ...LIST2, ...LIST3];
export function giveCreativeKit(p) {
  const out = [];
  const mark = (it) => { try { it.setLore([KIT_LORE]); } catch (e) { /* ignore */ } return it; };
  const id = (n) => norm(n);
  const mk = (name, n) => { const it = new mc.ItemStack(id(name), n); return it; };
  const pearl = mk("ender_pearl", 16); pearl.amount = pearl.maxAmount || 16;
  const rocket = mk("firework_rocket", 64); rocket.amount = rocket.maxAmount || 64;
  out.push(mark(pearl), mark(rocket));
  const worn = [];
  const ench = MAIN_FLAT();
  const piece = (name, slot) => {
    try { worn.push([slot, mark(enchantStack(p, mk(name, 1), ench))]); } catch (e) { /* item missing in this version */ }
  };
  piece("netherite_helmet", "Head");
  piece("netherite_leggings", "Legs");
  piece("netherite_boots", "Feet");
  let chest = null;
  try { chest = mark(enchantStack(p, mk("netherite_chestplate", 1), ench)); } catch (e) { /* ignore */ }
  let elytra = null;
  try { elytra = mark(enchantStack(p, mk("elytra", 1), [["unbreaking", 3], ["mending", 1]])); } catch (e) { /* ignore */ }
  for (const [slot, it] of worn) equipItem(p, slot, it);
  if (elytra) equipItem(p, "Chest", elytra); // wings on your back, chestplate in the inventory to swap in
  if (chest) out.push(chest);
  toInventory(p, out);
  notify(p, "§a[OK] §fCreative kit: ender pearls, fireworks, elytra and maxed netherite armor");
}

// ---------- keep on death ----------
const lastSnap = new Map(); // player id -> [{slot, item}]
const pendDeath = new Map(); // player name -> {snap, loc, dim, types}
function takeSnap(p, f) {
  const c = cont(p);
  const out = [];
  for (let i = 0; i < c.size; i++) {
    const it = c.getItem(i);
    if (it && eligible(f.kd, f.kdSel, it, true)) out.push({ slot: i, item: it.clone() });
  }
  try {
    const e = eq(p);
    for (const s of EQ) { const it = e.getEquipment(s); if (it && eligible(f.kd, f.kdSel, it, true)) out.push({ slot: s, item: it.clone() }); }
  } catch (x) { /* ignore */ }
  return out;
}
function sweepDrops(pd) {
  try {
    for (const e of pd.dim.getEntities({ type: "minecraft:item", location: pd.loc, maxDistance: 14 })) {
      try {
        const t = e.getComponent("minecraft:item").itemStack.typeId;
        if (pd.types.has(t)) e.remove();
      } catch (x) { /* gone */ }
    }
  } catch (x) { /* ignore */ }
}
function onDeath(ev) {
  const d = ev.deadEntity;
  if (!d || d.typeId !== "minecraft:player") return;
  const f = flags(d);
  if (!f.kd || f.kd === "off") return;
  const snap = lastSnap.get(d.id) || [];
  if (!snap.length) return;
  const pd = { snap, loc: d.location, dim: d.dimension, types: new Set(snap.map((s) => s.item.typeId)) };
  pendDeath.set(d.name, pd);
  for (const t of [0, 4, 12, 30, 80]) system.runTimeout(() => sweepDrops(pd), t);
}
function onRespawn(ev) {
  if (ev.initialSpawn) return;
  const p = ev.player;
  const pd = pendDeath.get(p.name);
  if (!pd) return;
  pendDeath.delete(p.name);
  system.runTimeout(() => {
    try {
      const c = cont(p);
      const left = [];
      for (const s of pd.snap) {
        if (typeof s.slot === "number") { if (!c.getItem(s.slot)) c.setItem(s.slot, s.item); else left.push(s.item); }
        else { try { eq(p).setEquipment(s.slot, s.item); } catch (e) { left.push(s.item); } }
      }
      if (left.length) toInventory(p, left);
      notify(p, "§a[Terminal] Kept " + pd.snap.length + " item stack(s) through death");
    } catch (e) { /* ignore */ }
  }, 5);
}

// ---------- keep on use (replenish / repair) ----------
const lastHeld = new Map(); // player id -> {slot, item}
const armed = new Map(); // player id -> {prev, until}
function snapHeld(p) {
  const slot = (() => { try { return p.selectedSlotIndex; } catch (e) { return 0; } })() || 0;
  let it;
  try { it = cont(p).getItem(slot); } catch (e) { it = undefined; }
  lastHeld.set(p.id, { slot, item: it ? it.clone() : null });
}
function arm(p) {
  const f = flags(p);
  if (!f.ku || f.ku === "off") return;
  const prev = lastHeld.get(p.id);
  if (!prev || !prev.item) return;
  if (!eligible(f.ku, f.kuSel, prev.item, false)) return;
  armed.set(p.id, { prev, until: system.currentTick + 60 });
  for (const t of [1, 6, 14, 30, 50]) system.runTimeout(() => checkArmed(p), t);
}
function checkArmed(p) {
  const a = armed.get(p.id);
  if (!a) return;
  try {
    const c = cont(p);
    const cur = c.getItem(a.prev.slot);
    const prev = a.prev.item;
    const used = !cur || cur.typeId !== prev.typeId || cur.amount < prev.amount || damageOf(cur) > damageOf(prev);
    if (used && (!cur || cur.typeId === prev.typeId || prev.amount >= 1)) {
      // a bucket turning empty keeps its slot; anything else leaves the slot empty or lower
      c.setItem(a.prev.slot, prev.clone());
    }
  } catch (e) { /* ignore */ }
  if (system.currentTick >= a.until) armed.delete(p.id);
}
export function onUseEvent(p) {
  try { if (p && p.typeId === "minecraft:player" && ANY) arm(p); } catch (e) { /* ignore */ }
}

// ---------- retained effects ----------
const badFx = new Map(); // "name:eff" -> failures
function retainEffects(p) {
  let have = new Set();
  try { have = new Set((p.getEffects ? p.getEffects() : []).filter((e) => (e.amplifier || 0) >= 200).map((e) => short(e.typeId || ""))); } catch (e) { /* ignore */ }
  for (const id of EFFECTS_GOOD) {
    if (have.has(id)) continue;
    const k = p.name + ":" + id;
    if ((badFx.get(k) || 0) >= 3) continue; // this game version does not accept it
    let ok = false;
    for (const c of effCmds("@s", id, 255, true)) { if (runPlain(p, c)) { ok = true; break; } }
    if (!ok) badFx.set(k, (badFx.get(k) || 0) + 1);
  }
}

// ---------- auto repair ----------
function repairAll(p) {
  try {
    const c = cont(p);
    for (let i = 0; i < c.size; i++) {
      const it = c.getItem(i);
      const d = it && dura(it);
      if (d && d.damage > 0) { d.damage = 0; c.setItem(i, it); }
    }
    const e = eq(p);
    for (const s of EQ) {
      const it = e.getEquipment(s);
      const d = it && dura(it);
      if (d && d.damage > 0) { d.damage = 0; e.setEquipment(s, it); }
    }
  } catch (x) { /* ignore */ }
}

// ---------- junk drops ----------
const seenItems = new Map(); // entity id -> tick
function clearJunk(p, f) {
  const junk = new Set((f.junkList && f.junkList.length ? f.junkList : JUNK_DEFAULT).map(short));
  try {
    for (const e of p.dimension.getEntities({ type: "minecraft:item", location: p.location, maxDistance: 8 })) {
      try {
        const t = short(e.getComponent("minecraft:item").itemStack.typeId);
        if (junk.has(t)) e.remove();
      } catch (x) { /* gone */ }
    }
  } catch (x) { /* ignore */ }
}

// ---------- deadly aura ----------
const firstSeen = new Map(); // entity id -> tick
function aura(p, f, now) {
  const delay = ((f.auraDelay || 3) * 20);
  const near = f.auraDrops === undefined ? 10 : f.auraDrops;
  const range = f.auraRange || 100;
  let list = [];
  try { list = p.dimension.getEntities({ families: ["monster"], location: p.location, maxDistance: range }); } catch (e) { return; }
  const live = new Set();
  for (const e of list) {
    try {
      if (BOSSES.includes(short(e.typeId)) || e.hasTag("term_puppet") || e.nameTag) continue;
      live.add(e.id);
      const t0 = firstSeen.get(e.id);
      if (t0 === undefined) { firstSeen.set(e.id, now); continue; }
      if (now - t0 < delay) continue;
      const l = e.location, q = p.location;
      const dist = Math.sqrt((l.x - q.x) ** 2 + (l.y - q.y) ** 2 + (l.z - q.z) ** 2);
      firstSeen.delete(e.id);
      if (dist <= near) e.kill(); // close up: normal death, drops and XP
      else e.remove(); // far away: silent, no drops, no XP
    } catch (x) { firstSeen.delete(e.id); }
  }
  if (firstSeen.size > 400) for (const id of [...firstSeen.keys()]) if (!live.has(id)) firstSeen.delete(id);
}

// ---------- armor hides while invisible ----------
const ARMOR_SLOTS = ["Head", "Chest", "Legs", "Feet"];
function hasInvis(p) { try { return !!p.getEffect("invisibility"); } catch (e) { return false; } }
export function hideArmor(p, force) {
  const f = flags(p);
  if (f.hidden && f.hidden.length) return;
  const c = cont(p);
  const moved = [];
  let e;
  try { e = eq(p); } catch (x) { return; }
  for (const s of ARMOR_SLOTS) {
    let it;
    try { it = e.getEquipment(s); } catch (x) { it = undefined; }
    if (!it) continue;
    let free = -1;
    for (let i = 0; i < c.size; i++) { if (!c.getItem(i)) { free = i; break; } }
    if (free < 0) continue; // no room: leave this piece on
    c.setItem(free, it);
    try { e.setEquipment(s, undefined); } catch (x) { c.setItem(free, undefined); continue; }
    moved.push({ s, slot: free, t: it.typeId });
  }
  if (moved.length) { f.hidden = moved; setJSON(KEY, all()); }
}
export function returnArmor(p) {
  const f = flags(p);
  if (!f.hidden || !f.hidden.length) return;
  const c = cont(p);
  let e;
  try { e = eq(p); } catch (x) { return; }
  for (const m of f.hidden) {
    let idx = -1;
    const at = c.getItem(m.slot);
    if (at && at.typeId === m.t) idx = m.slot;
    else for (let i = 0; i < c.size; i++) { const it = c.getItem(i); if (it && it.typeId === m.t) { idx = i; break; } }
    if (idx < 0) continue;
    const it = c.getItem(idx);
    try {
      const cur = e.getEquipment(m.s);
      if (cur) continue; // you put something else on meanwhile
      e.setEquipment(m.s, it);
      c.setItem(idx, undefined);
    } catch (x) { /* ignore */ }
  }
  delete f.hidden;
  setJSON(KEY, all());
}
function armorTick(p, f) {
  const inv = hasInvis(p);
  if (inv && !(f.hidden && f.hidden.length)) hideArmor(p);
  else if (!inv && f.hidden && f.hidden.length) returnArmor(p);
}

// ---------- the one shared loop ----------
let n = 0;
function tick() {
  n += 2;
  const players = world.getPlayers();
  for (const p of players) {
    const f = all()[p.name] || {};
    try {
      // armor hiding is ON by default for authorized players (turn it off in Automation)
      if (n % 10 === 0 && f.armor !== false && (isAuthorized(p) || (f.hidden && f.hidden.length))) armorTick(p, f);
      if (!ANY || !ON(f)) continue;
      if (f.ku && f.ku !== "off" && !armed.has(p.id)) snapHeld(p);
      if (n % 10 === 0 && f.kd && f.kd !== "off") lastSnap.set(p.id, takeSnap(p, f));
      if (n % 20 === 0 && f.fx) retainEffects(p);
      if (n % 20 === 0 && f.aura) aura(p, f, system.currentTick);
      if (n % 40 === 0 && f.repair) repairAll(p);
      if (n % 4 === 0 && f.junk) clearJunk(p, f);
    } catch (e) { /* one player's failure must not stop the loop */ }
  }
}
export function startAuto() {
  try { system.runInterval(tick, 2); } catch (e) { console.warn("[Terminal] automation loop unavailable: " + e); }
  const sub = (ev, fn, name) => { try { if (ev) ev.subscribe(fn); else console.warn("[Terminal] " + name + " event not available"); } catch (e) { console.warn("[Terminal] " + name + ": " + e); } };
  sub(world.afterEvents.entityDie, onDeath, "entityDie");
  sub(world.afterEvents.playerSpawn, onRespawn, "playerSpawn");
  sub(world.afterEvents.itemUse, (e) => onUseEvent(e.source), "itemUse");
  sub(world.afterEvents.itemUseOn, (e) => onUseEvent(e.source), "itemUseOn");
  sub(world.afterEvents.playerPlaceBlock, (e) => onUseEvent(e.player), "playerPlaceBlock");
  sub(world.afterEvents.playerBreakBlock, (e) => onUseEvent(e.player), "playerBreakBlock");
  sub(world.afterEvents.itemCompleteUse, (e) => onUseEvent(e.source), "itemCompleteUse");
  sub(world.afterEvents.entityHitEntity, (e) => onUseEvent(e.damagingEntity), "entityHitEntity");
}

// ---------- menus ----------
const onoff = (v) => (v ? "§aON" : "§foff");
const MODE_KD = { off: "off", all: "ALL items (like keepInventory, just for you)", term: "Terminal only", kit: "Creative kit + Terminal", sel: "Selected items" };
const MODE_KU = { off: "off", all: "EVERYTHING", kit: "Creative kit", sel: "Selected items" };

export const nodeFx = () => P((p) => `§bAll Good Effects, retained (come back after respawn / milk)  [${onoff(flags(subj(p)).fx)}§b]`, (c) => { const v = !flags(c.player).fx; setFlag(c.player, "fx", v); if (v) retainEffects(c.player); notify(c.player, v ? "§a[Terminal] Good effects will stay on" : "§e[Terminal] Retained effects off"); }, { stay: true, noRemember: true, key: "fx_toggle" });
export const nodeKit = () => P((p) => `§dCreative kit infinite (replenish + keep on death)  [${onoff(flags(subj(p)).kit)}§d]`, (c) => {
  const f = flags(c.player);
  const v = !f.kit;
  f.kit = v;
  if (v) { f.kd = "kit"; f.ku = "kit"; if (!hasKitItems(c.player)) giveCreativeKit(c.player); } else { if (f.kd === "kit") f.kd = "off"; if (f.ku === "kit") f.ku = "off"; }
  setFlag(c.player, "kit", v);
  notify(c.player, v ? "§a[Terminal] Creative kit: replenished when used and kept on death" : "§e[Terminal] Creative kit infinite off");
}, { stay: true, noRemember: true, key: "kit_toggle" });
export const nodeKuAll = () => P((p) => `§aAll items kept on use (replenished / repaired)  [${onoff(flags(subj(p)).ku === "all")}§a]`, (c) => { const f = flags(c.player); setFlag(c.player, "ku", f.ku === "all" ? "off" : "all"); notify(c.player, flags(c.player).ku === "all" ? "§a[Terminal] Everything you use is replenished" : "§e[Terminal] Keep-on-use off"); }, { stay: true, noRemember: true, key: "ku_all_toggle" });
export const nodeRepair = () => P((p) => `§eAuto repair whole inventory  [${onoff(flags(subj(p)).repair)}§e]`, (c) => { const v = !flags(c.player).repair; setFlag(c.player, "repair", v); if (v) repairAll(c.player); notify(c.player, v ? "§a[Terminal] Auto-repair on" : "§e[Terminal] Auto-repair off"); }, { stay: true, noRemember: true, key: "repair_toggle" });
export const nodeAura = () => P((p) => `§cDeadly aura  [${onoff(flags(subj(p)).aura)}§c]`, (c) => { const v = !flags(c.player).aura; setFlag(c.player, "aura", v); notify(c.player, v ? "§a[Terminal] Deadly aura on" : "§e[Terminal] Deadly aura off"); }, { stay: true, noRemember: true, key: "aura_toggle" });

function hasKitItems(p) {
  try { const c = cont(p); for (let i = 0; i < c.size; i++) { const it = c.getItem(i); if (it && isKit(it)) return true; } } catch (e) { /* ignore */ }
  return false;
}

const addHeld = (p, key) => {
  const it = (() => { try { return cont(p).getItem(p.selectedSlotIndex); } catch (e) { return null; } })();
  if (!it) { say(p, "§e[Terminal] Hold the item you want to add."); return; }
  const f = flags(p);
  f[key] = f[key] || [];
  const id = short(it.typeId);
  if (!f[key].includes(id)) f[key].push(id);
  setFlag(p, key, f[key]);
  notify(p, "§a[Terminal] Selected: " + f[key].join(", "));
};
const selTools = (key, name) => [
  P(`Add the item in my hand to the ${name} list`, (c) => addHeld(c.player, key), { noRemember: true }),
  T(`Type item ids for the ${name} list`, [txt("ids", "Item ids, separated by spaces", "", { ph: "ender_pearl firework_rocket" })], null, {
    noRemember: true, run: (v, c) => { const ids = v.ids.split(/[\s,]+/).filter(Boolean).map(short); const f = flags(c.player); setFlag(c.player, key, [...new Set([...(f[key] || []), ...ids])]); notify(c.player, "§a[Terminal] " + name + " list: " + flags(c.player)[key].join(", ")); },
  }),
  P(`Show the ${name} list`, (c) => say(c.player, "§e[Terminal] " + name + " list: " + ((flags(c.player)[key] || []).join(", ") || "(empty)")), { noRemember: true }),
  P(`Clear the ${name} list`, (c) => { setFlag(c.player, key, []); notify(c.player, "§e[Terminal] " + name + " list cleared"); }, { noRemember: true }),
];

export function automationMenu() {
  const mode = (key, label, map, list) => M(`${label}`, [
    ...Object.keys(map).map((k) => P((p) => `${flags(subj(p))[key] === k || (!flags(subj(p))[key] && k === "off") ? "§a> " : ""}${map[k]}`, (c) => { setFlag(c.player, key, k); notify(c.player, `§a[Terminal] ${label}: ${map[k]}`); }, { stay: true, noRemember: true, key: key + "_" + k })),
    ...selTools(list, "selected-items"),
  ], { title: label, perPlayer: true, body: (p) => `Now: ${(key === "kd" ? MODE_KD : MODE_KU)[flags(subj(p))[key] || "off"]}\nSelected items: ${(flags(subj(p))[list] || []).join(", ") || "(none)"}` });
  const junkMenu = M("Junk drops", [
    P((p) => `Don't pick up junk drops  [${onoff(flags(subj(p)).junk)}]`, (c) => { const v = !flags(c.player).junk; setFlag(c.player, "junk", v); notify(c.player, v ? "§a[Terminal] Junk drops are removed before you can pick them up" : "§e[Terminal] Junk filter off"); }, { stay: true, noRemember: true, key: "junk_toggle" }),
    T("Set the junk list", [txt("ids", "Item ids, separated by spaces (empty = default list)", "", { ph: "rotten_flesh bone string" })], null, {
      noRemember: true, run: (v, c) => { setFlag(c.player, "junkList", v.ids.split(/[\s,]+/).filter(Boolean).map(short)); notify(c.player, "§a[Terminal] Junk list updated"); },
    }),
    P("Show the junk list", (c) => say(c.player, "§e[Terminal] Junk: " + ((flags(c.player).junkList && flags(c.player).junkList.length ? flags(c.player).junkList : JUNK_DEFAULT).join(", "))), { noRemember: true }),
    P("Reset the junk list to default", (c) => { setFlag(c.player, "junkList", []); notify(c.player, "§e[Terminal] Default junk list"); }, { noRemember: true }),
  ], { title: "Junk drops", perPlayer: true });
  const auraMenu = M("Deadly aura", [
    nodeAura(),
    T("Aura settings", [
      num("delay", "Seconds a hostile lives after it appears", 3, { min: 0, max: 60, float: true }),
      num("drops", "Mobs closer than this many blocks drop loot and XP", 10, { min: 0, max: 128 }),
      num("range", "Aura range in blocks (very wide)", 100, { min: 8, max: 256 }),
    ], null, { noRemember: true, run: (v, c) => { const f = flags(c.player); f.auraDelay = v.delay; f.auraDrops = v.drops; f.auraRange = v.range; setFlag(c.player, "auraDelay", v.delay); notify(c.player, "§a[Terminal] Aura: " + v.delay + "s delay, loot within " + v.drops + ", range " + v.range); } }),
  ], { title: "Deadly aura", perPlayer: true, body: "Hostile mobs are removed a few seconds after they appear. Within the loot distance they die normally (drops + XP); farther away they vanish silently." });
  return M("§aProtection & Automation", [
    nodeFx(),
    P("Give the Creative kit now (pearls, fireworks, elytra, maxed armor)", (c) => giveCreativeKit(c.player), { key: "kit_give" }),
    nodeKit(),
    mode("kd", "Kept on death", MODE_KD, "kdSel"),
    mode("ku", "Kept on use", MODE_KU, "kuSel"),
    nodeKuAll(),
    nodeRepair(),
    junkMenu,
    auraMenu,
    P((p) => `Armor hides while I'm invisible  [${onoff(flags(subj(p)).armor !== false)}]`, (c) => { const v = flags(c.player).armor === false; setFlag(c.player, "armor", v); notify(c.player, v ? "§a[Terminal] Armor comes off while invisible and returns after" : "§e[Terminal] Armor hiding off"); }, { stay: true, noRemember: true, key: "armor_toggle" }),
  ], { title: "Automation", perPlayer: true, body: "Every toggle belongs to a player. Use 'Act on' at the top of the main menu to set them for someone else." });
}
"""
FILES['scripts/data.js'] = r"""// Terminal - static data lists (ids are Bedrock ids without the minecraft: prefix).
export const L = (s) => s.trim().split(/\s+/);

// ---------- effects ----------
export const EFFECTS_ALL = L(`speed slowness haste mining_fatigue strength instant_health instant_damage jump_boost nausea
regeneration resistance fire_resistance water_breathing invisibility blindness night_vision hunger weakness poison wither
health_boost absorption saturation levitation fatal_poison conduit_power slow_falling bad_omen village_hero darkness
trial_omen raid_omen wind_charged weaving oozing infested breath_of_the_nautilus`);
// everything that stays useful at amplifier 255 (speed + jump_boost are excluded on purpose)
export const EFFECTS_GOOD = L(`strength haste regeneration resistance fire_resistance water_breathing night_vision
health_boost absorption saturation conduit_power village_hero`);
export const EFFECTS_GOOD_OPT = ["breath_of_the_nautilus"]; // only exists on some versions: failures are ignored
// every negative effect, lethal instant_damage last
export const EFFECTS_BAD = L(`slowness mining_fatigue nausea blindness hunger weakness poison wither levitation fatal_poison
bad_omen darkness trial_omen raid_omen wind_charged weaving oozing infested instant_damage`);

// ---------- enchantments [id, max level] ----------
export const ENCHANTS = [
  ["protection", 4], ["fire_protection", 4], ["feather_falling", 4], ["blast_protection", 4], ["projectile_protection", 4],
  ["thorns", 3], ["respiration", 3], ["depth_strider", 3], ["aqua_affinity", 1], ["sharpness", 5], ["smite", 5],
  ["bane_of_arthropods", 5], ["knockback", 2], ["fire_aspect", 2], ["looting", 3], ["efficiency", 5], ["silk_touch", 1],
  ["unbreaking", 3], ["fortune", 3], ["power", 5], ["punch", 2], ["flame", 1], ["infinity", 1], ["luck_of_the_sea", 3],
  ["lure", 3], ["frost_walker", 2], ["mending", 1], ["impaling", 5], ["riptide", 3], ["loyalty", 3], ["channeling", 1],
  ["multishot", 1], ["piercing", 4], ["quick_charge", 3], ["soul_speed", 3], ["swift_sneak", 3], ["density", 5],
  ["breach", 4], ["wind_burst", 3], ["lunge", 3], ["binding", 1], ["vanishing", 1],
];
export const ENCH_MAX = Object.fromEntries(ENCHANTS);
// the user's chains (applied alt-first so the alt set wins conflicts)
export const LIST1 = [
  ["unbreaking", 3], ["sharpness", 5], ["protection", 4], ["fortune", 3], ["infinity", 1], ["depth_strider", 3], ["loyalty", 3],
  ["channeling", 1], ["density", 5], ["efficiency", 5], ["looting", 3], ["fire_aspect", 2], ["knockback", 2], ["power", 5],
  ["flame", 1], ["punch", 2], ["quick_charge", 3], ["multishot", 1], ["piercing", 4], ["impaling", 5], ["wind_burst", 3],
  ["luck_of_the_sea", 3], ["lure", 3], ["respiration", 3], ["aqua_affinity", 1], ["feather_falling", 4], ["swift_sneak", 3],
  ["soul_speed", 3], ["thorns", 3],
];
export const LIST2 = [
  ["mending", 1], ["silk_touch", 1], ["riptide", 3], ["fire_protection", 4], ["blast_protection", 4],
  ["projectile_protection", 4], ["breach", 4], ["frost_walker", 2], ["smite", 5],
];
export const LIST3 = [["bane_of_arthropods", 5]];

// best non-conflicting sets per item type (used by kits and the "enchant held item" presets)
export const SETS = {
  sword: [["sharpness", 5], ["unbreaking", 3], ["mending", 1], ["looting", 3], ["fire_aspect", 2], ["knockback", 2]],
  axe: [["sharpness", 5], ["efficiency", 5], ["unbreaking", 3], ["mending", 1]],
  pickaxe: [["efficiency", 5], ["unbreaking", 3], ["mending", 1], ["fortune", 3]],
  pickaxe_silk: [["efficiency", 5], ["unbreaking", 3], ["mending", 1], ["silk_touch", 1]],
  shovel: [["efficiency", 5], ["unbreaking", 3], ["mending", 1], ["fortune", 3]],
  hoe: [["efficiency", 5], ["unbreaking", 3], ["mending", 1], ["fortune", 3]],
  bow: [["power", 5], ["flame", 1], ["punch", 2], ["unbreaking", 3], ["infinity", 1], ["mending", 1]],
  crossbow_multi: [["quick_charge", 3], ["multishot", 1], ["unbreaking", 3], ["mending", 1]],
  crossbow_pierce: [["quick_charge", 3], ["piercing", 4], ["unbreaking", 3], ["mending", 1]],
  trident: [["impaling", 5], ["loyalty", 3], ["channeling", 1], ["unbreaking", 3], ["mending", 1]],
  trident_riptide: [["riptide", 3], ["impaling", 5], ["unbreaking", 3], ["mending", 1]],
  mace: [["density", 5], ["wind_burst", 3], ["unbreaking", 3], ["mending", 1], ["fire_aspect", 2]],
  mace_breach: [["breach", 4], ["wind_burst", 3], ["unbreaking", 3], ["mending", 1], ["fire_aspect", 2]],
  rod: [["luck_of_the_sea", 3], ["lure", 3], ["unbreaking", 3], ["mending", 1]],
  helmet: [["protection", 4], ["respiration", 3], ["aqua_affinity", 1], ["unbreaking", 3], ["mending", 1], ["thorns", 3]],
  chest: [["protection", 4], ["thorns", 3], ["unbreaking", 3], ["mending", 1]],
  legs: [["protection", 4], ["swift_sneak", 3], ["unbreaking", 3], ["mending", 1], ["thorns", 3]],
  boots: [["protection", 4], ["feather_falling", 4], ["depth_strider", 3], ["soul_speed", 3], ["unbreaking", 3], ["mending", 1], ["thorns", 3]],
  helmet_blast: [["blast_protection", 4], ["respiration", 3], ["aqua_affinity", 1], ["unbreaking", 3], ["mending", 1]],
  chest_blast: [["blast_protection", 4], ["unbreaking", 3], ["mending", 1]],
  legs_blast: [["blast_protection", 4], ["swift_sneak", 3], ["unbreaking", 3], ["mending", 1]],
  boots_blast: [["blast_protection", 4], ["feather_falling", 4], ["depth_strider", 3], ["unbreaking", 3], ["mending", 1]],
  helmet_fire: [["fire_protection", 4], ["respiration", 3], ["aqua_affinity", 1], ["unbreaking", 3], ["mending", 1]],
  chest_fire: [["fire_protection", 4], ["unbreaking", 3], ["mending", 1]],
  legs_fire: [["fire_protection", 4], ["unbreaking", 3], ["mending", 1]],
  boots_fire: [["fire_protection", 4], ["feather_falling", 4], ["depth_strider", 3], ["unbreaking", 3], ["mending", 1]],
  helmet_proj: [["projectile_protection", 4], ["respiration", 3], ["aqua_affinity", 1], ["unbreaking", 3], ["mending", 1]],
  chest_proj: [["projectile_protection", 4], ["unbreaking", 3], ["mending", 1]],
  legs_proj: [["projectile_protection", 4], ["unbreaking", 3], ["mending", 1]],
  boots_proj: [["projectile_protection", 4], ["feather_falling", 4], ["unbreaking", 3], ["mending", 1]],
  frost_boots: [["protection", 4], ["feather_falling", 4], ["frost_walker", 2], ["unbreaking", 3], ["mending", 1]],
  durable: [["unbreaking", 3], ["mending", 1]],
  shears: [["efficiency", 5], ["unbreaking", 3], ["mending", 1]],
};

// ---------- game rules [name, "bool"|"int"] ----------
export const GAMERULES = [
  ["commandblockoutput", "bool"], ["commandblocksenabled", "bool"], ["dodaylightcycle", "bool"], ["doentitydrops", "bool"],
  ["dofiretick", "bool"], ["doimmediaterespawn", "bool"], ["doinsomnia", "bool"], ["dolimitedcrafting", "bool"],
  ["domobloot", "bool"], ["domobspawning", "bool"], ["dotiledrops", "bool"], ["doweathercycle", "bool"],
  ["drowningdamage", "bool"], ["falldamage", "bool"], ["firedamage", "bool"], ["freezedamage", "bool"],
  ["functioncommandlimit", "int"], ["keepinventory", "bool"], ["maxcommandchainlength", "int"], ["mobgriefing", "bool"],
  ["naturalregeneration", "bool"], ["playerssleepingpercentage", "int"], ["pvp", "bool"], ["randomtickspeed", "int"],
  ["recipesunlock", "bool"], ["respawnblocksexplode", "bool"], ["sendcommandfeedback", "bool"], ["showbordereffect", "bool"],
  ["showcoordinates", "bool"], ["showdaysplayed", "bool"], ["showdeathmessages", "bool"], ["showtags", "bool"],
  ["spawnradius", "int"], ["tntexplodes", "bool"], ["tntexplosiondropdecay", "bool"], ["projectilescanbreakblocks", "bool"],
  ["locatorbar", "bool"], ["dodaylightcycle", "bool"],
].filter((g, i, a) => a.findIndex((x) => x[0] === g[0]) === i);
export const GR_TYPE = Object.fromEntries(GAMERULES);

// ---------- entities ----------
export const MOBS = L(`allay armadillo axolotl bat bee blaze bogged breeze camel cat cave_spider chicken cod cow creaking creeper
dolphin donkey drowned elder_guardian ender_dragon enderman endermite evoker fox frog ghast glow_squid goat guardian hoglin horse
husk iron_golem llama magma_cube mooshroom mule ocelot panda parrot phantom pig piglin piglin_brute pillager polar_bear
pufferfish rabbit ravager salmon sheep shulker silverfish skeleton skeleton_horse slime sniffer snow_golem spider squid stray
strider tadpole trader_llama tropicalfish turtle vex villager_v2 vindicator wandering_trader warden witch wither wither_skeleton
wolf zoglin zombie zombie_horse zombie_villager_v2 zombie_pigman happy_ghast nautilus zombie_nautilus camel_husk parched copper_golem`);
export const NONMOBS = L(`tnt xp_orb item lightning_bolt fireworks_rocket armor_stand npc boat chest_boat minecart chest_minecart
hopper_minecart tnt_minecart command_block_minecart ender_crystal falling_block arrow snowball egg ender_pearl thrown_trident
splash_potion lingering_potion xp_bottle fireball small_fireball dragon_fireball wither_skull wither_skull_dangerous
shulker_bullet wind_charge_projectile breeze_wind_charge_projectile area_effect_cloud evocation_fang eye_of_ender_signal
fishing_hook llama_spit leash_knot painting`);
export const ENTITIES = [...MOBS, ...NONMOBS];
export const HOSTILES = L(`blaze bogged breeze cave_spider creaking creeper drowned elder_guardian ender_dragon enderman endermite
evoker ghast guardian hoglin husk magma_cube phantom piglin_brute pillager ravager shulker silverfish skeleton slime spider stray
vex vindicator warden witch wither wither_skeleton zoglin zombie zombie_villager_v2 zombie_pigman`);

// ---------- world ----------
export const BIOMES = L(`plains sunflower_plains desert extreme_hills forest taiga swampland river hell the_end frozen_ocean
frozen_river ice_plains ice_mountains mushroom_island beach jungle stone_beach cold_beach birch_forest roofed_forest savanna
mesa ocean deep_ocean warm_ocean lukewarm_ocean cold_ocean deep_frozen_ocean flower_forest mangrove_swamp cherry_grove meadow
grove snowy_slopes jagged_peaks frozen_peaks stony_peaks dripstone_caves lush_caves deep_dark pale_garden bamboo_jungle
soulsand_valley crimson_forest warped_forest basalt_deltas badlands`);
export const STRUCTURES = L(`village ancient_city bastion_remnant buried_treasure end_city fortress mansion mineshaft monument
pillager_outpost ruined_portal ruins shipwreck stronghold trail_ruins trial_chambers desert_pyramid jungle_temple igloo
swamp_hut`);
export const DAMAGE_CAUSES = L(`none override contact entity_attack projectile suffocation fall fire fire_tick lava drowning
block_explosion entity_explosion void suicide magic wither starve anvil thorns falling_block piston fly_into_wall magma
fireworks lightning charging temperature freezing stalactite stalagmite ram_attack sonic_boom campfire soul_campfire
maces_smash`);
export const DIMENSIONS = [["Current dimension", ""], ["Overworld", "overworld"], ["Nether", "nether"], ["The End", "the_end"]];

export const COMMON_BLOCKS = L(`air stone cobblestone stone_bricks dirt grass_block sand gravel glass tinted_glass obsidian
crying_obsidian bedrock barrier water lava ice packed_ice blue_ice snow powder_snow oak_planks spruce_planks birch_planks
oak_log netherrack soul_sand soul_soil glowstone sea_lantern shroomlight redstone_block redstone_lamp tnt slime_block
honey_block iron_block gold_block diamond_block emerald_block netherite_block copper_block quartz_block smooth_stone
white_wool white_concrete black_concrete red_concrete blue_concrete green_concrete yellow_concrete orange_concrete
purple_concrete white_stained_glass light_block_15 light_block allow deny border_block structure_void command_block
mob_spawner end_portal_frame cobweb sponge wet_sponge amethyst_block calcite deepslate bricks sandstone terracotta
magma_block bone_block target hay_block dried_kelp_block scaffolding ladder rail iron_bars chest barrel bookshelf`);

export const PARTICLES = L(`minecraft:totem_particle minecraft:heart_particle minecraft:villager_happy minecraft:villager_angry
minecraft:explosion_particle minecraft:huge_explosion_emitter minecraft:lava_particle minecraft:basic_flame_particle
minecraft:soul_particle minecraft:note_particle minecraft:water_splash_particle minecraft:critical_hit_emitter
minecraft:large_smoke minecraft:ominous_spawning_particle minecraft:sculk_soul_particle minecraft:dragon_breath_trail
minecraft:end_chest minecraft:eyeofender_death_explode_particle minecraft:enchanting_table_particle minecraft:portal_directional
minecraft:conduit_particle minecraft:cauldron_explosion_emitter minecraft:rising_border_dust_particle minecraft:sparkler_emitter
minecraft:balloon_gas_particle minecraft:electric_spark_particle minecraft:shriek_particle minecraft:wax_particle`);

export const SOUNDS = L(`random.levelup random.orb random.explode random.anvil_land random.totem random.toast random.pop
mob.enderdragon.growl mob.wither.spawn mob.ghast.scream mob.warden.sonic_boom mob.creeper.say ambient.weather.thunder
ambient.cave note.pling note.harp note.bell note.bass beacon.activate beacon.deactivate block.bell.hit item.trident.thunder
horn.call.0 raid.horn portal.travel portal.trigger firework.launch firework.blast firework.twinkle mob.villager.yes
mob.villager.no mob.cat.meow mob.wolf.howl mob.parrot.imitate.creeper random.break random.bow random.click ui.toast.challenge_complete`);
export const MUSIC_TRACKS = L(`music.game music.menu music.creative music.credits music.end music.nether.crimson_forest
music.nether.nether_wastes music.nether.soul_sand_valley music.nether.basalt_deltas music.nether.warped_forest
music.overworld.deep_dark music.overworld.frozen_peaks music.overworld.jungle_and_forest music.overworld.lush_caves
music.overworld.stony_peaks music.overworld.swamp music.game.water record.cat record.13 record.pigstep record.otherside`);

export const HUD_ELEMENTS = L(`paperdoll armor tooltips touch_controls crosshair hotbar health xp food air_bubbles horse_health status_effects item_text`);
export const INPUT_PERMS = L(`camera movement lateral_movement sneak jump mount dismount move_forward move_backward move_left move_right`);
export const FOG_IDS = L(`minecraft:fog_default minecraft:fog_hell minecraft:fog_the_end minecraft:fog_crimson_forest
minecraft:fog_warped_forest minecraft:fog_soulsand_valley minecraft:fog_basalt_deltas minecraft:fog_bamboo_jungle
minecraft:fog_beach minecraft:fog_cold_taiga minecraft:fog_deep_dark minecraft:fog_desert minecraft:fog_forest
minecraft:fog_frozen_ocean minecraft:fog_jungle minecraft:fog_lukewarm_ocean minecraft:fog_mangrove_swamp
minecraft:fog_mesa minecraft:fog_plains minecraft:fog_savanna minecraft:fog_swampland minecraft:fog_taiga
minecraft:fog_warm_ocean minecraft:fog_ocean`);
export const MOB_EVENTS = L(`minecraft:pillager_patrols_event minecraft:wandering_trader_event minecraft:ender_dragon_event`);
export const LOOT_TABLES = L(`loot_tables/chests/simple_dungeon.json loot_tables/chests/abandoned_mineshaft.json
loot_tables/chests/buried_treasure.json loot_tables/chests/end_city_treasure.json loot_tables/chests/bastion_treasure.json
loot_tables/chests/ancient_city.json loot_tables/chests/stronghold_library.json loot_tables/chests/woodland_mansion.json
loot_tables/chests/underwater_ruin_big.json loot_tables/chests/spawn_bonus_chest.json loot_tables/chests/trial_chambers/reward.json
loot_tables/gameplay/fishing.json loot_tables/gameplay/fishing/treasure.json loot_tables/entities/zombie.json
loot_tables/entities/wither_skeleton.json loot_tables/entities/ender_dragon.json loot_tables/entities/warden.json`);

// command reference for the "Other commands" runner: [name, usage]
export const COMMAND_REF = [
  ["ability", "ability <player> <mayfly|mute|worldbuilder> <true|false>  (Education/some versions)"],
  ["aimassist", "aimassist <player> <clear | set ...>"],
  ["alwaysday", "alwaysday [true|false]"],
  ["camera", "camera <player> <fade|set|clear> ..."],
  ["camerashake", "camerashake <add|stop> <player> [intensity] [seconds] [positional|rotational]"],
  ["clearspawnpoint", "clearspawnpoint [player]"],
  ["clone", "clone <begin> <end> <dest> [replace|masked|filtered] [normal|force|move] [tileName]"],
  ["controlscheme", "controlscheme <player> set <scheme> | clear"],
  ["daylock", "daylock [true|false]"],
  ["dialogue", "dialogue <open|change> <npc> <player> [scene]"],
  ["event", "event entity <target> <event>"],
  ["fillbiome", "fillbiome <from> <to> <biome> [replace <biome>]"],
  ["fog", "fog <player> <push|pop|remove> <fogId> <userProvidedId>"],
  ["function", "function <path/to/function>"],
  ["gametest", "gametest <run|runthis|runset|clearall ...>"],
  ["help", "help [command|page]"],
  ["hud", "hud <player> <hide|reset> [elements...]"],
  ["immutableworld", "immutableworld <true|false>"],
  ["inputpermission", "inputpermission <query|set> <player> <permission> [enabled|disabled]"],
  ["kick", "kick <player> [reason]"],
  ["list", "list"],
  ["loot", "loot <give|insert|replace|spawn> ... <loot|kill|mine> ..."],
  ["me", "me <message>"],
  ["mobevent", "mobevent <event> [true|false]"],
  ["music", "music <play|queue|stop|volume> ..."],
  ["msg", "msg <player> <message>"],
  ["permission", "permission <list|reload>"],
  ["playanimation", "playanimation <target> <animation> [nextState] [stopExpression] [controller]"],
  ["reload", "reload [all]"],
  ["replaceitem", "replaceitem <block|entity> ..."],
  ["ride", "ride <riders> <start_riding|stop_riding|evict_riders|summon_rider|summon_ride> ..."],
  ["say", "say <message>"],
  ["schedule", "schedule <delay|on_area_loaded> ..."],
  ["scriptevent", "scriptevent <namespace:id> [message]"],
  ["seed", "seed"],
  ["setmaxplayers", "setmaxplayers <number>"],
  ["stopsound", "stopsound <player> [sound]"],
  ["tag", "tag <target> <add|remove|list> [name]"],
  ["tellraw", "tellraw <target> {\"rawtext\":[{\"text\":\"hi\"}]}"],
  ["testfor", "testfor <target>"],
  ["testforblock", "testforblock <pos> <block> [states]"],
  ["testforblocks", "testforblocks <begin> <end> <dest> [all|masked]"],
  ["titleraw", "titleraw <target> <title|subtitle|actionbar> <json>"],
  ["transfer", "transfer <player> <host> [port]"],
  ["volumearea", "volumearea <add|remove|list|remove_all> ..."],
  ["allowlist", "allowlist <add|remove|list|on|off|reload> [name]"],
  ["ops", "ops list|reload"],
];
"""
FILES['scripts/forms.js'] = r"""// Terminal - generic UI engine: menus, presets, parameter forms.
import { ui, system, st, run, say, fail, exec, targetOptions, parseCoords, targetsOf, targetLabel, world } from "./lib.js";

export const clean = (s) => String(s).replace(/§./g, "");
// Forms sit on grey: grey/dark text vanishes there. Brighten every dim or dark colour code.
const BRIGHT = { 0: "f", 1: "9", 2: "a", 3: "b", 4: "c", 5: "d", 6: "e", 7: "f", 8: "f" };
export const vis = (s) => String(s).replace(/§([0-8])/g, (m, c) => "§" + BRIGHT[c]);
const norm2 = (o) => (Array.isArray(o) ? o : [String(o), o]);

// ---------- node builders ----------
export const M = (label, items, o = {}) => ({ type: "menu", label, items, ...o }); // sub menu
export const P = (label, run, o = {}) => ({ type: "preset", label, run, ...o }); // run(ctx) -> command(s) | void
export const C = (label, cmds, o = {}) => ({ type: "preset", label, cmds, ...o }); // fixed command(s)
export const T = (label, params, build, o = {}) => ({ type: "tool", label, params, build, ...o }); // parameter form
export const A = (label, action, o = {}) => ({ type: "action", label, action, ...o }); // custom flow

// ---------- parameter builders ----------
export const tgt = (k = "t", label = "Target", o = {}) => ({ k, t: "target", label, kind: "player", ...o });
export const ent = (k = "t", label = "Target", o = {}) => ({ k, t: "target", label, kind: "entity", ...o });
export const txt = (k, label, def = "", o = {}) => ({ k, t: "text", label, def, ...o });
export const num = (k, label, def = 0, o = {}) => ({ k, t: "num", label, def: String(def), ...o });
export const sld = (k, label, min, max, def, step = 1) => ({ k, t: "slider", label, min, max, def, step });
export const dd = (k, label, opts, def = 0) => ({ k, t: "dd", label, opts: opts.map(norm2), def });
export const tog = (k, label, def = false) => ({ k, t: "toggle", label, def });
export const pick = (k, label, list, def = 0, o = {}) => ({ k, t: "pick", label, list: list.map(norm2), def, ...o });
export const pos = (k = "pos", label = "Position", def = "~ ~ ~", o = {}) => ({
  k, t: "text", kind: "pos", label: label + " (x y z, ~ = relative)", def, ph: "~ ~ ~", req: true, ...o,
});

// ---------- showing forms ----------
export function showForm(p, form, cb, tries = 0) {
  let pr;
  try { pr = form.show(p); } catch (e) { fail(p, e, "form"); return; }
  pr.then((res) => {
    if (res.canceled) {
      if (res.cancelationReason === "UserBusy" && tries < 40) {
        system.runTimeout(() => showForm(p, form, cb, tries + 1), 5);
      }
      return;
    }
    try { cb(res); } catch (e) { fail(p, e, "menu"); }
  }).catch((e) => fail(p, e, "form"));
}

export function confirmThen(p, text, yes, no) {
  const f = new ui.ActionFormData().title("§cAre you sure?").body(vis(text)).button("§cYES - do it").button("Cancel");
  showForm(p, f, (res) => {
    if (res.selection === 0) yes(); else if (no) no();
  });
}

// ---------- menus ----------
export function openMenu(p, menu, trail = []) {
  let items = typeof menu.items === "function" ? menu.items(p) : menu.items;
  items = (items || []).filter(Boolean);
  const form = new ui.ActionFormData().title(vis(menu.title || clean(menu.label || "Terminal")));
  const body = typeof menu.body === "function" ? menu.body(p) : menu.body;
  if (body) form.body(vis(body));
  for (const it of items) form.button(vis(typeof it.label === "function" ? it.label(p) : it.label));
  const nav = [];
  if (trail.length > 0) { form.button("§f<< Back"); nav.push("back"); }
  if (trail.length > 1) { form.button("§f[ Main menu ]"); nav.push("home"); }
  showForm(p, form, (res) => {
    const sel = res.selection;
    if (sel < items.length) {
      runNode(p, items[sel], menu, trail);
    } else {
      const act = nav[sel - items.length];
      if (act === "back") openMenu(p, trail[trail.length - 1], trail.slice(0, -1));
      else if (act === "home") openMenu(p, trail[0], []);
    }
  });
}

function labelOf(node, p) {
  return clean(typeof node.label === "function" ? node.label(p) : node.label);
}

// Menus flagged perPlayer (Player, Items, Ghost...) run once for each player picked with "Act on" at the top of the main menu.
const scopedNode = (node, menu, trail) => !node.noTarget && (node.scopeFlag !== undefined ? node.scopeFlag : [...trail, menu].some((m) => m && m.perPlayer));
export function runAs(p, scoped, fn) {
  const subs = scoped ? targetsOf(p) : [p];
  if (!subs.length) { say(p, "§e[Terminal] The player you chose to act on is not online."); return; }
  const prev = run.actor;
  for (const pp of subs) {
    run.actor = p;
    try { fn(pp); } catch (e) { fail(p, e, "target " + pp.name); } finally { run.actor = prev; }
  }
}
export function openTargetPicker(p, back) {
  const names = world.getPlayers().filter((x) => x.name !== p.name).map((x) => x.name);
  const opts = ["Myself", "Everyone (including me)", "Everyone except me", ...names.map((n) => "Player: " + n)];
  const cur = st.target[p.name] || { mode: "self" };
  let d = cur.mode === "all" ? 1 : cur.mode === "others" ? 2 : cur.mode === "player" ? Math.max(0, names.indexOf(cur.name)) + 3 : 0;
  if (d >= opts.length) d = 0;
  const f = new ui.ModalFormData().title("Act on...").dropdown("Presets, kits, effects, enchants, ghost mode, etc. will run on:", opts, d);
  showForm(p, f, (res) => {
    const i = (res.formValues || [])[0] || 0;
    st.target[p.name] = i === 0 ? { mode: "self" } : i === 1 ? { mode: "all" } : i === 2 ? { mode: "others" } : { mode: "player", name: names[i - 3] };
    say(p, "§a[Terminal] Now acting on: " + targetLabel(p));
    if (back) back();
  });
}
const remember = (label, replay) => { st.last = { label, replay }; };

export function runNode(p, node, menu, trail) {
  const back = () => system.runTimeout(() => openMenu(p, menu, trail), 2);
  // after a command runs the menu stays closed (unless "keep menu open" is switched on in Info & Settings)
  const done = () => { if (st.keepOpen) back(); };
  try {
    if (node.type === "menu") { openMenu(p, node, [...trail, menu]); return; }
    if (node.type === "preset") {
      const act = (pp) => {
        try {
          const out = node.cmds !== undefined ? node.cmds : node.run({ player: pp });
          if (out) exec(pp, out, { feedback: node.feedback, opt: node.opt, label: labelOf(node, pp) });
        } catch (e) { fail(pp, e, labelOf(node, pp)); }
      };
      const sc = scopedNode(node, menu, trail);
      const fire = (pl) => runAs(pl, sc, act);
      if (!node.noRemember) remember(labelOf(node, p), (pl) => (node.confirm ? confirmThen(pl, node.confirm, () => fire(pl)) : fire(pl)));
      const go = () => { fire(p); if (node.stay) back(); else done(); };
      if (node.confirm) confirmThen(p, node.confirm, go, back); else go();
      return;
    }
    if (node.type === "tool") { openTool(p, node, back, undefined, done, scopedNode(node, menu, trail) && !(node.params || []).some((q) => q.t === "target" && !q.sub)); return; }
    if (node.type === "action") { node.action(p, back, (m) => openMenu(p, m, [...trail, menu])); return; }
  } catch (e) {
    fail(p, e, labelOf(node, p));
    back();
  }
}

// ---------- parameter forms ----------
export function openTool(p, tool, back, raw, done, scoped) {
  done = done || back;
  const form = new ui.ModalFormData().title(String(tool.title || labelOf(tool, p)).slice(0, 48));
  const layout = [];
  let i = 0;
  for (const prm of tool.params) {
    const rv = raw ? raw[i] : undefined;
    const L = vis(prm.label);
    if (prm.t === "text" || prm.t === "num") {
      form.textField(L, String(prm.ph || ""), rv !== undefined ? String(rv) : String(prm.def === undefined ? "" : prm.def));
      layout.push({ prm, i }); i += 1;
    } else if (prm.t === "slider") {
      form.slider(L, prm.min, prm.max, prm.step, rv !== undefined ? rv : prm.def);
      layout.push({ prm, i }); i += 1;
    } else if (prm.t === "toggle") {
      form.toggle(L, rv !== undefined ? !!rv : !!prm.def);
      layout.push({ prm, i }); i += 1;
    } else if (prm.t === "dd") {
      const d = rv !== undefined ? rv : prm.def || 0;
      form.dropdown(L, prm.opts.map((o) => String(o[0])), Math.min(Math.max(0, d), prm.opts.length - 1));
      layout.push({ prm, i }); i += 1;
    } else if (prm.t === "target") {
      const opts = targetOptions(p, prm.kind);
      const d = rv !== undefined ? rv : prm.def || 0;
      form.dropdown(L, opts.map((o) => o[0]), Math.min(Math.max(0, d), opts.length - 1));
      form.textField("   Custom selector (only if 'Custom' is chosen)", "@a[r=10] or PlayerName", raw && raw[i + 1] !== undefined ? String(raw[i + 1]) : "");
      layout.push({ prm, i, opts }); i += 2;
    } else if (prm.t === "pick") {
      const d = rv !== undefined ? rv : prm.def || 0;
      form.dropdown(L, prm.list.map((o) => String(o[0])), Math.min(Math.max(0, d), prm.list.length - 1));
      form.textField("   ...or type a custom id here (overrides the list)", "", raw && raw[i + 1] !== undefined ? String(raw[i + 1]) : "");
      layout.push({ prm, i }); i += 2;
    }
  }
  showForm(p, form, (res) => {
    const vals = res.formValues || [];
    const v = {};
    const errs = [];
    for (const ent of layout) {
      const prm = ent.prm;
      const x = vals[ent.i];
      const nm = clean(prm.label);
      switch (prm.t) {
        case "text": {
          const s = String(x === undefined || x === null ? "" : x).trim();
          if (!s && prm.req) errs.push(nm + ": required");
          else if (s && prm.kind === "pos" && !parseCoords(s)) errs.push(nm + ": need 3 values, e.g. ~ ~ ~ or 10 64 -5");
          v[prm.k] = s;
          break;
        }
        case "num": {
          const s = String(x === undefined || x === null ? "" : x).trim();
          if (!s) {
            if (prm.req) errs.push(nm + ": required");
            v[prm.k] = "";
          } else {
            const n = Number(s);
            if (!isFinite(n)) errs.push(nm + ": must be a number");
            else if (prm.int !== false && !Number.isInteger(n) && prm.float !== true) errs.push(nm + ": must be a whole number");
            else if (prm.min !== undefined && n < prm.min) errs.push(nm + ": must be at least " + prm.min);
            else if (prm.max !== undefined && n > prm.max) errs.push(nm + ": must be at most " + prm.max);
            v[prm.k] = n;
          }
          break;
        }
        case "slider": v[prm.k] = x; break;
        case "toggle": v[prm.k] = !!x; break;
        case "dd": {
          const o = prm.opts[x] || prm.opts[0];
          v[prm.k] = o[1]; v[prm.k + "_i"] = x; v[prm.k + "_l"] = o[0];
          break;
        }
        case "target": {
          const o = ent.opts[x] || ent.opts[0];
          if (o[1] === null) {
            const c = String(vals[ent.i + 1] === undefined ? "" : vals[ent.i + 1]).trim();
            if (!c) errs.push(nm + ": custom selector is empty");
            v[prm.k] = /^[@"]/.test(c) ? c : '"' + c.replace(/"/g, "") + '"';
          } else v[prm.k] = o[1];
          v[prm.k + "_i"] = x;
          break;
        }
        case "pick": {
          const c = String(vals[ent.i + 1] === undefined ? "" : vals[ent.i + 1]).trim();
          const o = prm.list[x] || prm.list[0];
          v[prm.k] = c || o[1];
          v[prm.k + "_i"] = x;
          break;
        }
        default: break;
      }
    }
    if (errs.length) {
      for (const e of errs.slice(0, 5)) say(p, "§c[Terminal] " + e);
      system.runTimeout(() => openTool(p, tool, back, vals, done, scoped), 3);
      return;
    }
    const act = (pp) => {
      try {
        const out = tool.run ? tool.run(v, { player: pp }) : tool.build(v, { player: pp });
        if (out) exec(pp, out, { feedback: tool.feedback, opt: tool.opt, label: labelOf(tool, pp) });
      } catch (e) { fail(pp, e, labelOf(tool, pp)); }
    };
    const cf = typeof tool.confirm === "function" ? tool.confirm(v) : tool.confirm;
    const fire = (pl) => runAs(pl, !!scoped, act);
    if (!tool.noRemember) remember(labelOf(tool, p), (pl) => (cf ? confirmThen(pl, cf, () => fire(pl)) : fire(pl)));
    const go = () => { fire(p); if (tool.stay) back(); else done(); };
    if (cf) confirmThen(p, cf, go, back); else go();
  });
}
"""
FILES['scripts/kits.js'] = r"""// Terminal - kits. Every id is checked against the game's real item registry at run time,
// so ids that do not exist in your game version are skipped (and listed) instead of crashing.
import { L, SETS, MOBS } from "./data.js";
import { st, itemIds, blockIds, giveEntries, collectBoxes, short, notify, say, setHeld, heldItem, mc } from "./lib.js";
import { M, P, A, confirmThen } from "./forms.js";

const E = (id, n = "stack", ench, equip) => ({ id, n, ench, equip });
const S = (str, n = "stack") => L(str).map((id) => E(id, n));
const COLORS = L("white orange magenta light_blue yellow lime pink gray light_gray silver cyan purple blue brown green red black");
const col = (suffix, n = "stack") => COLORS.map((c) => E(`${c}_${suffix}`, n));
const WOODS = L("oak spruce birch jungle acacia dark_oak mangrove cherry pale_oak bamboo crimson warped");

// registry-driven family: every item whose id matches the regex
function fam(re, n = "stack") {
  const ids = itemIds();
  if (!ids) return [];
  return ids.map(short).filter((i) => re.test(i)).map((i) => E(i, n));
}

// ---------- curated lists ----------
const GOD_ARMOR = [
  E("netherite_helmet", 1, SETS.helmet, "Head"), E("netherite_chestplate", 1, SETS.chest, "Chest"),
  E("netherite_leggings", 1, SETS.legs, "Legs"), E("netherite_boots", 1, SETS.boots, "Feet"),
];
const ARMOR_ALT = (suffix, set) => ["helmet", "chestplate", "leggings", "boots"].map((p, i) =>
  E(`netherite_${p}`, 1, SETS[["helmet", "chest", "legs", "boots"][i] + suffix]));
const GOD_WEAPONS = [
  E("netherite_sword", 1, SETS.sword), E("mace", 1, SETS.mace), E("mace", 1, SETS.mace_breach),
  E("netherite_axe", 1, SETS.axe), E("netherite_pickaxe", 1, SETS.pickaxe), E("netherite_pickaxe", 1, SETS.pickaxe_silk),
  E("netherite_shovel", 1, SETS.shovel), E("netherite_hoe", 1, SETS.hoe), E("bow", 1, SETS.bow),
  E("crossbow", 1, SETS.crossbow_multi), E("crossbow", 1, SETS.crossbow_pierce), E("trident", 1, SETS.trident),
  E("trident", 1, SETS.trident_riptide), E("shield", 1, SETS.durable), E("fishing_rod", 1, SETS.rod),
  E("elytra", 1, SETS.durable), E("shears", 1, SETS.shears), E("flint_and_steel", 1, SETS.durable),
  E("netherite_spear", 1, [["lunge", 3], ["unbreaking", 3], ["mending", 1]]), E("turtle_helmet", 1, SETS.helmet),
];
const GOD_FOOD = [
  ...S("enchanted_golden_apple golden_apple golden_carrot cooked_beef cooked_porkchop cooked_mutton cooked_salmon baked_potato bread"),
  E("honey_bottle", "stack"), E("totem_of_undying", 8), E("milk_bucket", 2),
];
const GOD_COMBAT = [
  ...S("ender_pearl wind_charge firework_rocket arrow spectral_arrow experience_bottle obsidian crying_obsidian web cobweb end_crystal respawn_anchor glowstone tnt cobblestone slime_block honey_block scaffolding ladder oak_planks anvil totem_of_undying"),
  E("water_bucket", 3), E("lava_bucket", 2), E("powder_snow_bucket", 2), E("flint_and_steel", 1),
];

const MINERAL_BLOCKS = S(`diamond_block netherite_block gold_block emerald_block iron_block lapis_block redstone_block coal_block
amethyst_block copper_block exposed_copper weathered_copper oxidized_copper raw_iron_block raw_copper_block raw_gold_block
quartz_block honey_block slime_block bone_block dried_kelp_block hay_block`);
const ORE_BLOCKS = S(`coal_ore iron_ore copper_ore gold_ore redstone_ore lapis_ore emerald_ore diamond_ore deepslate_coal_ore
deepslate_iron_ore deepslate_copper_ore deepslate_gold_ore deepslate_redstone_ore deepslate_lapis_ore deepslate_emerald_ore
deepslate_diamond_ore nether_gold_ore quartz_ore ancient_debris budding_amethyst amethyst_cluster`);
const GEMS_INGOTS = S(`diamond netherite_ingot netherite_scrap gold_ingot iron_ingot copper_ingot emerald lapis_lazuli redstone coal
charcoal quartz amethyst_shard raw_iron raw_gold raw_copper gold_nugget iron_nugget glowstone_dust prismarine_shard
prismarine_crystals echo_shard resin_brick`);
const RARE = [
  ...S("nether_star beacon heart_of_the_sea nautilus_shell dragon_egg conduit enchanted_golden_apple sponge shulker_shell ender_chest netherite_upgrade_smithing_template recovery_compass name_tag saddle diamond_horse_armor golden_horse_armor iron_horse_armor leather_horse_armor wolf_armor heavy_core mace trial_key ominous_trial_key ominous_bottle breeze_rod sniffer_egg turtle_egg wither_skeleton_skull dragon_head creeper_head zombie_head skeleton_skull piglin_head player_head"),
  E("totem_of_undying", 8), E("elytra", 1), E("trident", 1),
];

const ILLEGAL_ITEMS = [
  ...S(`command_block repeating_command_block chain_command_block command_block_minecart structure_block structure_void jigsaw
barrier border_block allow deny light_block bedrock invisible_bedrock end_portal_frame mob_spawner budding_amethyst
reinforced_deepslate petrified_oak_slab farmland grass_path dirt_path info_update info_update2 reserved6 glowingobsidian netherreactor
unknown trial_spawner vault infested_stone infested_cobblestone infested_stone_bricks infested_mossy_stone_bricks
infested_cracked_stone_bricks infested_chiseled_stone_bricks infested_deepslate monster_egg sculk_shrieker sculk_catalyst
sculk_sensor calibrated_sculk_sensor sculk_vein chorus_flower chorus_plant frogspawn dragon_egg frosted_ice
knowledge_book debug_stick chemistry_table lab_table material_reducer element_constructor compound underwater_torch underwater_tnt
colored_torch_rg colored_torch_bp balloon ice_bomb glow_stick sparkler medicine bleach super_fertilizer camera portfolio board
poster npc_spawn_egg agent_spawn_egg spawn_egg lit_redstone_lamp lit_furnace lit_blast_furnace lit_smoker lit_pumpkin
unlit_redstone_torch powered_repeater powered_comparator unpowered_comparator daylight_detector_inverted double_stone_slab
double_wooden_slab standing_banner wall_banner standing_sign wall_sign portal end_portal end_gateway fire soul_fire water
flowing_water lava flowing_lava moving_block piston_arm_collision sticky_piston_arm_collision bubble_column tripwire
frame glow_frame hard_glass hard_stained_glass stained_glass_pane_hard double_plant`),
  ...Array.from({ length: 16 }, (_, i) => E(`light_block_${i}`, "stack")),
  ...Array.from({ length: 119 }, (_, i) => E(`element_${i}`, "stack")),
  ...S("hard_black_stained_glass hard_blue_stained_glass hard_brown_stained_glass hard_cyan_stained_glass hard_gray_stained_glass hard_green_stained_glass hard_light_blue_stained_glass hard_light_gray_stained_glass hard_lime_stained_glass hard_magenta_stained_glass hard_orange_stained_glass hard_pink_stained_glass hard_purple_stained_glass hard_red_stained_glass hard_white_stained_glass hard_yellow_stained_glass"),
];

// blocks that cannot exist as an item (water, fire, portals...): placed with /setblock
export const TECH_BLOCK_CANDIDATES = L(`fire soul_fire water flowing_water lava flowing_lava portal end_portal end_gateway
moving_block piston_arm_collision sticky_piston_arm_collision bubble_column tripwire standing_sign wall_sign standing_banner
wall_banner lit_redstone_lamp lit_furnace lit_blast_furnace lit_smoker lit_pumpkin unlit_redstone_torch powered_repeater
unpowered_repeater powered_comparator unpowered_comparator daylight_detector_inverted lit_redstone_ore lit_deepslate_redstone_ore
frosted_ice invisible_bedrock info_update info_update2 reserved6 glowingobsidian netherreactor unknown double_stone_slab
double_wooden_slab double_plant stonecutter cauldron brewing_stand reeds pumpkin_stem melon_stem carrots potatoes wheat beetroot
cocoa nether_wart sweet_berry_bush bamboo_sapling kelp seagrass coral_fan_hang item.bed bed skull flower_pot campfire
soul_campfire hopper unpowered_comparator end_rod lectern bell`);

// ---------- delivery ----------
function giver(label, getEntries, o = {}) {
  return P(label, (ctx) => {
    const entries = typeof getEntries === "function" ? getEntries() : getEntries;
    if (!entries.length) { notify(ctx.player, "§e[Terminal] Nothing to give (item registry unavailable or empty)."); return; }
    giveEntries(ctx.player, entries, { label, chests: o.chests });
  }, o.confirm ? { confirm: o.confirm } : {});
}

const dedupe = (entries) => {
  const seen = new Set();
  return entries.filter((e) => {
    const k = e.id + "|" + (e.ench ? JSON.stringify(e.ench) : "");
    if (seen.has(k)) return false;
    seen.add(k);
    return true;
  });
};

const ALL_COLORED = () => dedupe([
  ...col("wool"), ...col("carpet"), ...col("concrete"), ...col("concrete_powder"), ...col("stained_glass"),
  ...col("stained_glass_pane"), ...col("terracotta"), ...col("glazed_terracotta"), ...col("shulker_box"), ...col("bed", 1),
  ...col("candle"), ...col("dye"), ...col("bundle", 1), ...col("banner", 1),
]).concat([E("undyed_shulker_box", 1), E("hardened_clay"), E("clay"), E("glass"), E("glass_pane"), E("tinted_glass"), E("candle")]);

const deliveryButton = {
  type: "action",
  label: () => "§6Delivery: " + ({ chests: "CHESTS beside you", shulkers: "SHULKER BOXES beside you", inv: "Inventory (overflow drops)" })[st.deliver] + " §7(tap to switch)",
  action: (p, back) => { st.deliver = ({ inv: "chests", chests: "shulkers", shulkers: "inv" })[st.deliver] || "inv"; back(); },
};

const eggs = () => {
  const reg = fam(/_spawn_egg$/);
  return reg.length ? reg : MOBS.map((m) => E(`${m}_spawn_egg`));
};

function rareFamilies() {
  return [
    giver("Spawn eggs (every mob)", eggs),
    giver("Music discs (all)", () => fam(/^(music_disc_|record_)/)),
    giver("Armor trim templates (all)", () => fam(/smithing_template$/)),
    giver("Pottery sherds (all)", () => fam(/pottery_sherd$/)),
    giver("Banner patterns (all)", () => fam(/banner_pattern$/)),
    giver("Heads / skulls", () => S("player_head creeper_head zombie_head skeleton_skull wither_skeleton_skull piglin_head dragon_head")),
    giver("Dyes (all)", () => col("dye")),
    giver("Saplings, leaves & plants", () => fam(/_(sapling|leaves)$|^(azalea|flowering_azalea|mangrove_propagule|vine|glow_lichen|moss_block|moss_carpet|big_dripleaf|small_dripleaf|spore_blossom|hanging_roots|lily_pad|sea_pickle|bamboo|cactus|sugar_cane|kelp|seagrass|fern|large_fern|short_grass|tall_grass|dead_bush|pitcher_plant|torchflower|pink_petals|wildflowers|leaf_litter|bush|firefly_bush|cactus_flower)/)),
    giver("Flowers (all)", () => S("dandelion poppy blue_orchid allium azure_bluet red_tulip orange_tulip white_tulip pink_tulip oxeye_daisy cornflower lily_of_the_valley wither_rose sunflower lilac rose_bush peony torchflower pitcher_plant open_eyeblossom closed_eyeblossom")),
    giver("Corals (all)", () => fam(/coral/)),
    giver("Seeds, crops & farming", () => S("wheat_seeds pumpkin_seeds melon_seeds beetroot_seeds torchflower_seeds pitcher_pod wheat carrot potato poisonous_potato beetroot melon_slice pumpkin carved_pumpkin melon_block sweet_berries glow_berries cocoa_beans nether_wart bone_meal composter hay_block dried_kelp_block sugar_cane bamboo kelp cactus brown_mushroom red_mushroom crimson_fungus warped_fungus")),
    giver("Food (everything edible)", () => S("apple golden_apple enchanted_golden_apple melon_slice sweet_berries glow_berries carrot golden_carrot potato baked_potato poisonous_potato beetroot beetroot_soup mushroom_stew rabbit_stew suspicious_stew bread cookie cake pumpkin_pie dried_kelp beef cooked_beef porkchop cooked_porkchop mutton cooked_mutton chicken cooked_chicken rabbit cooked_rabbit cod cooked_cod salmon cooked_salmon tropical_fish pufferfish rotten_flesh spider_eye honey_bottle chorus_fruit milk_bucket ominous_bottle")),
    giver("Mob drops & misc materials", () => S("bone string spider_eye gunpowder ender_pearl ender_eye blaze_rod blaze_powder ghast_tear magma_cream slime_ball feather leather rabbit_hide rabbit_foot phantom_membrane scute turtle_scute armadillo_scute nautilus_shell ink_sac glow_ink_sac prismarine_shard prismarine_crystals shulker_shell nether_star dragon_breath fermented_spider_eye egg paper book writable_book enchanted_book map empty_map clock compass spyglass lead name_tag saddle bucket glass_bottle brick clay_ball flint stick bowl")),
  ];
}

export function kitsMenu() {
  const god = M("§cGod PvP Kit (enchanted, max level)", [
    giver("§cGIVE EVERYTHING (armor + weapons + food + blocks)", () => dedupe([...GOD_ARMOR, ...GOD_WEAPONS, ...GOD_FOOD, ...GOD_COMBAT]), { confirm: "Gives the full God kit. Excess goes into chests or drops at your feet." }),
    giver("Armor: Netherite, Prot IV (auto-equips)", GOD_ARMOR),
    giver("Armor: Blast Protection set", () => ARMOR_ALT("_blast")),
    giver("Armor: Fire Protection set", () => ARMOR_ALT("_fire")),
    giver("Armor: Projectile Protection set", () => ARMOR_ALT("_proj")),
    giver("Weapons & tools (all enchanted)", GOD_WEAPONS),
    giver("Food & healing", GOD_FOOD),
    giver("Combat blocks & throwables", GOD_COMBAT),
  ], { title: "God PvP Kit" });

  const riches = M("§6Riches Kit", [
    giver("§6GIVE EVERYTHING VALUABLE", () => dedupe([...MINERAL_BLOCKS, ...ORE_BLOCKS, ...GEMS_INGOTS, ...RARE]), { confirm: "Gives every valuable block, ore, gem and rare item." }),
    giver("Mineral blocks (64 each)", MINERAL_BLOCKS),
    giver("Ore blocks (all ores, deepslate, nether)", ORE_BLOCKS),
    giver("Ingots, gems & raw materials", GEMS_INGOTS),
    giver("Rare & endgame items", RARE),
    giver("Enchanted Golden Apples (stacks)", () => [E("enchanted_golden_apple", "stack"), E("enchanted_golden_apple", "stack"), E("golden_apple", "stack")]),
  ], { title: "Riches Kit" });

  const illegals = M("§4Illegals (admin / unobtainable)", [
    giver("§4GIVE EVERY ILLEGAL ITEM", () => dedupe(ILLEGAL_ITEMS), { confirm: "Gives every illegal / technical item that exists in this game version (command blocks, barriers, light blocks, border, allow/deny, structure blocks, jigsaw, spawners, hard glass, chemistry...). Goes to chests if it does not fit." }),
    giver("Command blocks (all 3 + minecart)", () => S("command_block repeating_command_block chain_command_block command_block_minecart")),
    giver("Structure blocks, jigsaw & void", () => S("structure_block structure_void jigsaw")),
    giver("Barrier, border, allow, deny", () => S("barrier border_block allow deny")),
    giver("Light blocks (all 16 levels)", () => dedupe([...Array.from({ length: 16 }, (_, i) => E(`light_block_${i}`)), E("light_block")])),
    giver("Spawners, spawner eggs & vault", () => S("mob_spawner trial_spawner vault end_portal_frame budding_amethyst reinforced_deepslate bedrock invisible_bedrock")),
    giver("Infested / technical solids", () => S("infested_stone infested_cobblestone infested_stone_bricks infested_mossy_stone_bricks infested_cracked_stone_bricks infested_chiseled_stone_bricks infested_deepslate monster_egg petrified_oak_slab farmland grass_path dirt_path frosted_ice glowingobsidian netherreactor info_update info_update2 reserved6 unknown")),
    giver("Education / chemistry items", () => dedupe([...S("chemistry_table lab_table material_reducer element_constructor compound underwater_torch underwater_tnt colored_torch_rg colored_torch_bp balloon ice_bomb glow_stick sparkler medicine bleach super_fertilizer camera portfolio board poster"), ...Array.from({ length: 119 }, (_, i) => E(`element_${i}`))])),
    giver("Hard (unbreakable-style) stained glass", () => ILLEGAL_ITEMS.filter((e) => e.id.startsWith("hard_"))),
    P("§4Place EVERY block that has no item form (grid)", (ctx) => placeTechBlocks(ctx.player), { confirm: "Places every block that cannot be held as an item (fire, water, lava, portals, powered/lit blocks, banners, signs...) in a grid in front of you. This overwrites blocks in a roughly 40 x 40 area." }),
  ], { title: "Illegals" });

  const utility = M("§bUtility Kit", [
    giver("§bGIVE EVERYTHING USEFUL", () => dedupe([...UTIL_MOVE(), ...UTIL_WORK(), ...UTIL_LIGHT(), ...UTIL_REDSTONE(), ...UTIL_BUCKETS()]), { confirm: "Gives all utility pages at once." }),
    giver("Movement & transport", UTIL_MOVE),
    giver("Workstations & containers", UTIL_WORK),
    giver("Buckets & liquids", UTIL_BUCKETS),
    giver("Light & safety", UTIL_LIGHT),
    giver("Redstone & automation", UTIL_REDSTONE),
    giver("Basic tools (unenchanted, every tier)", () => fam(/_(sword|pickaxe|axe|shovel|hoe|spear)$|^(bow|crossbow|trident|mace|shears|fishing_rod|flint_and_steel|brush|spyglass|compass|clock|lead|saddle|carrot_on_a_stick|warped_fungus_on_a_stick)$/, 1)),
    giver("All armor (every tier, unenchanted)", () => fam(/_(helmet|chestplate|leggings|boots|horse_armor)$|^(elytra|shield|turtle_helmet|wolf_armor)$/, 1)),
  ], { title: "Utility Kit" });

  const building = M("§aBuilding Kit (by family)", [
    giver("§aALL colored blocks (16 colors each)", ALL_COLORED, { confirm: "Wool, carpet, concrete, powder, glass, terracotta, glazed, shulkers, beds, candles, dyes... Goes to chests if it does not fit." }),
    giver("Wool + carpet", () => dedupe([...col("wool"), ...col("carpet")])),
    giver("Concrete + powder", () => dedupe([...col("concrete"), ...col("concrete_powder")])),
    giver("Glass + panes (stained too)", () => dedupe([...col("stained_glass"), ...col("stained_glass_pane"), E("glass"), E("glass_pane"), E("tinted_glass")])),
    giver("Terracotta + glazed", () => dedupe([...col("terracotta"), ...col("glazed_terracotta"), E("hardened_clay")])),
    giver("Shulker boxes (all colors)", () => dedupe([...col("shulker_box", 1), E("undyed_shulker_box", 1)])),
    giver("Beds, candles, banners", () => dedupe([...col("bed", 1), ...col("candle"), ...col("banner", 1)])),
    giver("Planks, logs & wood (all types)", () => fam(/(_planks|_log|_wood|_stem|_hyphae|bamboo_block|bamboo_mosaic)$|^stripped_/)),
    giver("Stairs (every type)", () => fam(/_stairs$/)),
    giver("Slabs (every type)", () => fam(/_slab$/)),
    giver("Walls (every type)", () => fam(/_wall$/)),
    giver("Fences & gates", () => fam(/_fence(_gate)?$/)),
    giver("Doors & trapdoors", () => fam(/_(door|trapdoor)$/)),
    giver("Buttons & pressure plates", () => fam(/_(button|pressure_plate)$/)),
    giver("Signs & hanging signs", () => fam(/_(hanging_)?sign$/)),
    giver("Boats, rafts & chest boats", () => fam(/_(chest_)?(boat|raft)$/, 1)),
    giver("Copper (all stages, waxed)", () => fam(/copper/)),
    giver("Stone, deepslate, tuff, mud & bricks", () => fam(/(stone|cobble|granite|diorite|andesite|deepslate|tuff|mud|brick|sandstone|prismarine|purpur|quartz|blackstone|basalt|calcite|dripstone|obsidian)/)),
    giver("Nether & End blocks", () => fam(/(nether|crimson|warped|soul_|shroomlight|glowstone|end_stone|chorus|magma|ancient_debris)/)),
    giver("Ice, snow, sand, gravel, dirt & natural", () => fam(/(ice|snow|sand$|gravel|dirt|grass_block|mycelium|podzol|clay|moss|mud|farmland|rooted|netherrack)/)),
    giver("Lighting blocks", UTIL_LIGHT),
  ], { title: "Building Kit" });

  const everything = M("§dEverything (registry-driven)", [
    giver("§dEVERY ITEM IN THE GAME (to chests)", () => (itemIds() || []).map((i) => E(short(i))), { chests: true, confirm: "Places many chests beside you (it can be 50+) filled with every single item this game version has. This overwrites blocks next to you." }),
    giver("Every BLOCK item (to chests)", () => {
      const b = new Set(blockIds() || []);
      return (itemIds() || []).filter((i) => b.has(i)).map((i) => E(short(i)));
    }, { chests: true, confirm: "Every item that is also a block, in chests beside you." }),
    giver("Every non-block item (to chests)", () => {
      const b = new Set(blockIds() || []);
      return (itemIds() || []).filter((i) => !b.has(i)).map((i) => E(short(i), 1));
    }, { chests: true, confirm: "Every item that is not a block, in chests beside you." }),
    ...rareFamilies(),
  ], { title: "Everything" });

  return M("§cKits & Item Giver", [
    deliveryButton,
    P("Collect the shulker boxes beside me (breaks them; they drop to you full)", (c) => { const n = collectBoxes(c.player); notify(c.player, n ? "§a[Terminal] Collected " + n + " shulker box(es)" : "§e[Terminal] No placed shulker boxes to collect"); }, { noRemember: true, noTarget: true }),
    god, riches, illegals, utility, building, everything,
  ], { title: "Kits", body: "Every kit checks ids against this game's registry. Enchanted gear is made with real /enchant at max level and armor auto-equips." });
}

// ---------- utility page contents ----------
function UTIL_MOVE() {
  return dedupe([
    ...S("elytra firework_rocket ender_pearl wind_charge saddle carrot_on_a_stick warped_fungus_on_a_stick lead rail powered_rail detector_rail activator_rail ice packed_ice blue_ice slime_block honey_block"),
    ...fam(/(minecart|_boat|_raft)$/, 1), ...S("minecart chest_minecart hopper_minecart tnt_minecart furnace_minecart command_block_minecart", 1),
    ...S("leather_horse_armor iron_horse_armor golden_horse_armor diamond_horse_armor copper_horse_armor wolf_armor", 1),
    E("trident", 1, SETS.trident_riptide),
  ]);
}
function UTIL_WORK() {
  return dedupe([
    ...fam(/shulker_box$/, 1),
    ...S("ender_chest chest trapped_chest barrel crafting_table furnace blast_furnace smoker anvil enchanting_table bookshelf chiseled_bookshelf grindstone smithing_table loom cartography_table fletching_table stonecutter_block stonecutter lectern composter brewing_stand cauldron beacon conduit jukebox note_block bell campfire soul_campfire lodestone respawn_anchor crafter hopper dropper dispenser decorated_pot"),
    E("anvil", 4), E("chipped_anvil", 1), E("damaged_anvil", 1),
  ]);
}
function UTIL_BUCKETS() {
  return [E("water_bucket", 4), E("lava_bucket", 4), E("powder_snow_bucket", 2), E("milk_bucket", 2), ...fam(/_bucket$/, 1).filter((e) => !/^(water|lava|powder_snow|milk)_bucket$/.test(e.id)), E("bucket", 4), E("glass_bottle", "stack")];
}
function UTIL_LIGHT() {
  return dedupe([
    ...S("torch soul_torch redstone_torch copper_torch lantern soul_lantern copper_lantern sea_lantern glowstone shroomlight end_rod redstone_lamp candle ochre_froglight verdant_froglight pearlescent_froglight jack_o_lantern lit_pumpkin glow_berries glow_frame glow_ink_sac"),
    ...fam(/candle$|copper_bulb$|^light_block/), ...S("totem_of_undying", 1), E("shield", 1), E("golden_apple", "stack"),
  ]);
}
function UTIL_REDSTONE() {
  return dedupe([
    ...S("redstone repeater comparator observer piston sticky_piston hopper dropper dispenser lever tripwire_hook daylight_detector target lightning_rod redstone_torch redstone_lamp tnt slime_block honey_block note_block jukebox sculk_sensor calibrated_sculk_sensor sculk_shrieker crafter rail powered_rail detector_rail activator_rail"),
    ...fam(/_(button|pressure_plate)$/), ...fam(/copper_bulb$/),
  ]);
}

// Place every block with no item form in a grid in front of the player (script side, /setblock)
function placeTechBlocks(p) {
  const items = new Set(itemIds() || []);
  const blocks = blockIds();
  let ids = TECH_BLOCK_CANDIDATES;
  if (blocks) ids = Array.from(new Set([...blocks.filter((b) => !items.has(b)).map(short), ...TECH_BLOCK_CANDIDATES.filter((c) => blocks.includes("minecraft:" + c))]));
  const bx = Math.floor(p.location.x) + 3;
  const by = Math.floor(p.location.y);
  const bz = Math.floor(p.location.z);
  let ok = 0;
  const bad = [];
  ids.forEach((id, i) => {
    const x = bx + (i % 20) * 2;
    const z = bz + Math.floor(i / 20) * 2;
    try { p.runCommand(`setblock ${x} ${by} ${z} ${id}`); ok++; } catch (e) { bad.push(id); }
  });
  notify(p, "§a[OK] §fplaced " + ok + " of " + ids.length + " technical blocks in a grid");
  if (bad.length) say(p, "§7[Terminal] " + bad.length + " could not be placed (the game refuses to place them): " + bad.slice(0, 25).join(", ") + (bad.length > 25 ? "..." : ""));
}
"""
FILES['scripts/lib.js'] = r"""// Terminal - core library: command runner, item delivery, targets, registry helpers.
// NOTE: "import * as" is used on purpose. A named import of something this game/API
// version does not export would stop the whole script from loading ("could not load main").
import * as mc from "@minecraft/server";
import * as ui from "@minecraft/server-ui";

export { mc, ui };
export const world = mc.world;
export const system = mc.system;

export const OWNER = "magicaldroid"; // matched case-insensitively
export const ACCESS_TAG = "terminal_admin"; // /tag <player> add terminal_admin

// Session state (resets when the world reloads)
export const st = {
  silent: true, // hide the game's own command feedback in chat
  silentApplied: false,
  notify: "bar", // "bar" (action bar) or "chat"
  deliver: "inv", // kit delivery: "inv" or "chests"
  last: null, // {label, replay(player)} - the last action, re-run by "Repeat last action"
  keepOpen: false, // true = reopen the menu after every command (old behaviour)
  quiet: true, // Terminal messages are only ever delivered to authorized players
  target: {}, // per user: {mode:"self"|"all"|"others"|"player", name}
  errors: [],
  fails: [], // recent failed commands {cmd, err}
};
// who is running a command right now (so messages about a target go to the operator, never to the target)
export const run = { actor: null };

export function isAuthorized(p) {
  try {
    if (p.name.toLowerCase() === OWNER) return true;
    return p.hasTag(ACCESS_TAG);
  } catch (e) {
    return false;
  }
}

// ---------- messaging ----------
function route(p, m) {
  let to = p;
  if (run.actor && run.actor !== p) { to = run.actor; m = "§f[" + p.name + "] " + m; }
  if (st.quiet && !isAuthorized(to)) return null; // other players never see Terminal output
  return { to, m };
}
export function say(p, m) {
  const r = route(p, m);
  if (!r) return;
  try { r.to.sendMessage(r.m); } catch (e) { /* ignore */ }
}
export function bar(p, m) {
  const r = route(p, m);
  if (!r) return;
  try { r.to.onScreenDisplay.setActionBar(r.m); } catch (e) { try { r.to.sendMessage(r.m); } catch (x) { /* ignore */ } }
}
export function targetsOf(p) {
  const t = st.target[p.name] || { mode: "self" };
  const all = world.getPlayers();
  if (t.mode === "all") return all;
  if (t.mode === "others") return all.filter((x) => x.name !== p.name);
  if (t.mode === "player") return all.filter((x) => x.name === t.name);
  return [p];
}
export function targetLabel(p) {
  const t = st.target[p.name] || { mode: "self" };
  return t.mode === "all" ? "Everyone" : t.mode === "others" ? "Everyone else" : t.mode === "player" ? t.name : "Myself";
}
export function notify(p, m) {
  if (st.notify === "chat") say(p, m); else bar(p, m);
}
export function trunc(s, n) {
  s = String(s);
  return s.length > n ? s.slice(0, n - 1) + "..." : s;
}
export function errText(e) {
  try {
    if (e === undefined || e === null) return "unknown error";
    if (typeof e === "string") return e;
    return e.message || e.name || String(e);
  } catch (x) {
    return "unknown error";
  }
}
export function fail(p, e, where) {
  const t = errText(e);
  st.errors.push((where ? where + ": " : "") + t);
  if (st.errors.length > 30) st.errors.shift();
  say(p, "§c[Terminal] Error" + (where ? " in " + where : "") + ": " + t);
}

// ---------- ids ----------
export const norm = (id) => (String(id).includes(":") ? String(id) : "minecraft:" + id);
export const short = (id) => (String(id).startsWith("minecraft:") ? String(id).slice(10) : String(id));
export const qn = (name) => '"' + String(name).replace(/"/g, "") + '"';

let _items, _blocks, _ents;
export function itemIds() {
  if (_items !== undefined) return _items;
  try { _items = mc.ItemTypes.getAll().map((t) => t.id); if (!_items.length) _items = null; } catch (e) { _items = null; }
  return _items;
}
export function blockIds() {
  if (_blocks !== undefined) return _blocks;
  try { _blocks = mc.BlockTypes.getAll().map((t) => t.id); if (!_blocks.length) _blocks = null; } catch (e) { _blocks = null; }
  return _blocks;
}
export function entityIds() {
  if (_ents !== undefined) return _ents;
  try { _ents = mc.EntityTypes.getAll().map((t) => t.id); if (!_ents.length) _ents = null; } catch (e) { _ents = null; }
  return _ents;
}

// ---------- command execution ----------
function runOne(p, cmd) {
  try {
    const r = p.runCommand(cmd);
    const n = r && typeof r.successCount === "number" ? r.successCount : 1;
    return n > 0 ? { ok: true } : { ok: false, err: "the game reported 0 successes (nothing matched, or it was already so)" };
  } catch (e) {
    return { ok: false, err: errText(e) };
  }
}
export const tryCmd = (p, cmd) => runOne(p, cmd); // {ok, err}
export function runPlain(p, cmd) {
  return runOne(p, cmd).ok;
}

// cmds: string | array. An element may itself be an array = alternatives (first that works wins).
// opts: {feedback:true} show the game's own output (locate, time query...), {opt:true} do not report failures
export function exec(p, cmds, opts = {}) {
  const list = (Array.isArray(cmds) ? cmds : [cmds]).filter(Boolean);
  if (!list.length) return [];
  ensureSilent(p);
  const fb = !!opts.feedback && st.silent;
  if (fb) runOne(p, "gamerule sendcommandfeedback true");
  const results = [];
  for (const c of list) {
    const alts = Array.isArray(c) ? c : [c];
    let r = null;
    for (const a of alts) {
      r = runOne(p, a);
      r.cmd = a;
      if (r.ok) break;
    }
    r.opt = !!opts.opt;
    results.push(r);
  }
  if (fb) runOne(p, "gamerule sendcommandfeedback false");
  if (!opts.quiet) report(p, results, opts);
  return results;
}

export function logFail(cmd, err) {
  st.fails.push({ cmd: String(cmd), err: String(err) });
  if (st.fails.length > 40) st.fails.shift();
}
function report(p, results, opts) {
  const ok = results.filter((r) => r.ok).length;
  const bad = results.filter((r) => !r.ok && !r.opt);
  for (const b of bad) logFail(b.cmd, b.err);
  if (results.length === 1 && ok === 1) {
    notify(p, "§a[OK] §f/" + trunc(results[0].cmd, 70));
  } else if (bad.length === 0) {
    notify(p, "§a[OK] §f" + ok + "/" + results.length + " commands ran" + (opts.label ? " §f(" + opts.label + ")" : ""));
  } else {
    notify(p, "§e" + ok + " ok, §c" + bad.length + " failed §f(details in chat)");
    for (const b of bad.slice(0, 6)) say(p, "§c[X] /" + trunc(b.cmd, 80) + " §f- " + trunc(b.err, 90));
    if (bad.length > 6) say(p, "§7...and " + (bad.length - 6) + " more failed.");
  }
}

export function ensureSilent(p) {
  if (st.silentApplied || !st.silent) return;
  st.silentApplied = true;
  runOne(p, "gamerule commandblockoutput false");
  runOne(p, "gamerule sendcommandfeedback false");
}
export function setSilent(p, on) {
  st.silent = on;
  st.silentApplied = false;
  runOne(p, "gamerule sendcommandfeedback " + (on ? "false" : "true"));
  runOne(p, "gamerule commandblockoutput " + (on ? "false" : "true"));
  st.silentApplied = on;
}

// effect command with "infinite" and a 1,000,000 second fallback for older versions
export function effCmds(target, id, amp, hide = true) {
  const instant = id === "instant_health" || id === "instant_damage";
  const h = hide ? " true" : "";
  const ids = id === "village_hero" ? ["village_hero", "hero_of_the_village"] : [id];
  const out = [];
  for (const i of ids) {
    if (instant) out.push(`effect ${target} ${i} 1 ${amp}${h}`);
    else {
      out.push(`effect ${target} ${i} infinite ${amp}${h}`);
      out.push(`effect ${target} ${i} 1000000 ${amp}${h}`);
    }
  }
  return out; // alternatives
}
export function effTimed(target, id, secs, amp, hide = true) {
  const ids = id === "village_hero" ? ["village_hero", "hero_of_the_village"] : [id];
  return ids.map((i) => `effect ${target} ${i} ${secs} ${amp}${hide ? " true" : ""}`);
}

// ---------- targets ----------
export function targetOptions(p, kind) {
  const o = [
    ["Myself (@s)", "@s"],
    ["Everyone (@a)", "@a"],
    ["Everyone except me", "@a[name=!" + qn(p.name) + "]"],
    ["Nearest player (@p)", "@p"],
    ["Random player (@r)", "@r"],
  ];
  if (kind === "entity") {
    o.push(["All entities (@e)", "@e"]);
    o.push(["All non-player entities", "@e[type=!player]"]);
    o.push(["All mobs (no players/items)", "@e[type=!player,type=!item,type=!xp_orb]"]);
    o.push(["Hostile mobs", "@e[family=monster]"]);
    o.push(["Nearest non-player entity", "@e[type=!player,c=1]"]);
  }
  try {
    for (const pl of world.getPlayers()) {
      if (pl.name !== p.name) o.push(["Player: " + pl.name, qn(pl.name)]);
    }
  } catch (e) { /* ignore */ }
  o.push(["Custom (type it in the box below)", null]);
  return o;
}

// Resolve a selector string to Player objects (only the simple selectors this UI creates)
export function resolvePlayers(p, sel) {
  try {
    const all = world.getPlayers();
    if (sel === "@s" || sel === "@p") return [p];
    if (sel === "@a") return all;
    if (sel.startsWith("@a[name=!")) return all.filter((x) => x.name !== p.name);
    if (sel === "@r") return all.length ? [all[Math.floor(Math.random() * all.length)]] : [];
    if (sel.startsWith('"')) {
      const n = sel.replace(/"/g, "");
      return all.filter((x) => x.name === n);
    }
  } catch (e) { /* ignore */ }
  return null; // unsupported selector for script-side logic
}

// ---------- dynamic properties with in-memory fallback ----------
const mem = {};
export function getProp(k) {
  try {
    const v = world.getDynamicProperty(k);
    if (v !== undefined) return v;
  } catch (e) { /* ignore */ }
  return mem[k];
}
export function setProp(k, v) {
  mem[k] = v;
  try { world.setDynamicProperty(k, v); } catch (e) { /* ignore */ }
}
export function getJSON(k, d) {
  try { const v = getProp(k); return v ? JSON.parse(v) : d; } catch (e) { return d; }
}
export function setJSON(k, v) {
  setProp(k, JSON.stringify(v));
}

// ---------- inventory / items ----------
export function inventoryOf(p) {
  return p.getComponent("minecraft:inventory").container;
}
export function heldSlot(p) {
  let s;
  try { s = p.selectedSlotIndex; } catch (e) { /* ignore */ }
  if (s === undefined) { try { s = p.selectedSlot; } catch (e) { /* ignore */ } }
  return s === undefined ? 0 : s;
}
function setHeldSlot(p, i) {
  try { p.selectedSlotIndex = i; } catch (e) { /* ignore */ }
  try { p.selectedSlot = i; } catch (e) { /* ignore */ }
}
export function heldItem(p) {
  try { return inventoryOf(p).getItem(heldSlot(p)); } catch (e) { return undefined; }
}
export function setHeld(p, item) {
  inventoryOf(p).setItem(heldSlot(p), item);
}

export function makeStacks(id, count) {
  const out = [];
  const probe = new mc.ItemStack(norm(id), 1);
  const max = probe.maxAmount || 64;
  if (count === "stack") return [new mc.ItemStack(norm(id), max)]; // one full stack of whatever this item stacks to
  let left = Math.max(1, count);
  while (left > 0) {
    const n = Math.min(left, max);
    out.push(new mc.ItemStack(norm(id), n));
    left -= n;
  }
  return out;
}

// Enchants a fresh stack by temporarily putting it in the held slot and using /enchant
export function enchantStack(p, stack, ench) {
  const inv = inventoryOf(p);
  const S = heldSlot(p);
  const orig = inv.getItem(S);
  let done = stack;
  try {
    inv.setItem(S, stack);
    for (const [id, lvl] of ench) runOne(p, `enchant @s ${id} ${lvl}`);
    done = inv.getItem(S) || stack;
  } finally {
    try { inv.setItem(S, orig); } catch (e) { /* ignore */ }
  }
  return done;
}

export function equipItem(p, slot, item) {
  try {
    const eq = p.getComponent("minecraft:equippable");
    const cur = eq.getEquipment(slot);
    eq.setEquipment(slot, item);
    if (cur) {
      const left = inventoryOf(p).addItem(cur);
      if (left) p.dimension.spawnItem(left, p.location);
    }
    return true;
  } catch (e) {
    return false;
  }
}

export function toInventory(p, stacks) {
  const inv = inventoryOf(p);
  let dropped = 0;
  for (const s of stacks) {
    let left;
    try { left = inv.addItem(s); } catch (e) { left = s; }
    if (left) {
      try { p.dimension.spawnItem(left, p.location); dropped++; } catch (e) { /* ignore */ }
    }
  }
  return { dropped, chests: 0 };
}

function toChests(p, stacks) {
  const dim = p.dimension;
  const base = { x: Math.floor(p.location.x) + 2, y: Math.floor(p.location.y), z: Math.floor(p.location.z) };
  let ci = 0;
  let container = null;
  let chests = 0;
  let dropped = 0;
  const spot = (i) => ({ x: base.x + (i % 10) * 2, y: base.y, z: base.z + Math.floor(i / 10) * 2 });
  const nextChest = () => {
    for (let tries = 0; tries < 200; tries++) {
      const loc = spot(ci++);
      try {
        const b = dim.getBlock(loc);
        if (!b) continue;
        b.setType("minecraft:chest");
        const b2 = dim.getBlock(loc);
        const c = b2.getComponent("minecraft:inventory").container;
        chests++;
        return c;
      } catch (e) { /* try next */ }
    }
    return null;
  };
  for (const s of stacks) {
    let left = s;
    while (left) {
      if (!container) container = nextChest();
      if (!container) { try { dim.spawnItem(left, p.location); dropped++; } catch (e) { /* ignore */ } left = undefined; break; }
      try { left = container.addItem(left); } catch (e) { left = undefined; }
      if (left) container = null; // chest full -> next one
    }
  }
  return { dropped, chests };
}

export const boxes = []; // shulker boxes placed by the last deliveries: {d, x, y, z}
function toShulkers(p, stacks) {
  const inShulker = stacks.filter((s) => !/shulker_box$/.test(s.typeId));
  const rest = stacks.filter((s) => /shulker_box$/.test(s.typeId)); // a shulker box cannot hold another one
  const dim = p.dimension;
  const base = { x: Math.floor(p.location.x) + 2, y: Math.floor(p.location.y), z: Math.floor(p.location.z) + 3 };
  let ci = 0, n = 0, dropped = 0, container = null;
  const nextBox = () => {
    for (let tries = 0; tries < 200; tries++) {
      const k = ci++;
      const loc = { x: base.x + (k % 10) * 2, y: base.y, z: base.z + Math.floor(k / 10) * 2 };
      try {
        const b = dim.getBlock(loc);
        if (!b) continue;
        b.setType("minecraft:undyed_shulker_box");
        const c = dim.getBlock(loc).getComponent("minecraft:inventory").container;
        n++;
        boxes.push({ d: p.dimension.id, ...loc });
        return c;
      } catch (e) { /* try next */ }
    }
    return null;
  };
  for (const s of inShulker) {
    let left = s;
    while (left) {
      if (!container) container = nextBox();
      if (!container) { try { dim.spawnItem(left, p.location); dropped++; } catch (e) { /* ignore */ } left = undefined; break; }
      try { left = container.addItem(left); } catch (e) { left = undefined; }
      if (left) container = null;
    }
  }
  const extra = rest.length ? toChests(p, rest) : { dropped: 0, chests: 0 };
  return { dropped: dropped + extra.dropped, chests: extra.chests, shulkers: n };
}
// break the placed boxes so they drop as items (contents stay inside) and pull them to the player
export function collectBoxes(p) {
  let n = 0;
  for (const b of boxes.splice(0)) {
    try {
      const d = world.getDimension(b.d);
      d.runCommand(`setblock ${b.x} ${b.y} ${b.z} air destroy`);
      n++;
    } catch (e) { /* ignore */ }
  }
  runPlain(p, "execute as @e[type=item,r=40] at @s run tp @s " + "@p");
  return n;
}

// entries: [{id, n, ench:[[id,lvl]...], equip:"Head"|"Chest"|"Legs"|"Feet"|"Offhand"}]
export function giveEntries(p, entries, opts = {}) {
  const items = itemIds();
  const has = items ? new Set(items) : null;
  const stacks = [];
  const skipped = [];
  let enchanted = 0;
  let equipped = 0;
  for (const e of entries) {
    const id = norm(e.id);
    if (has && !has.has(id)) { skipped.push(short(id)); continue; }
    try {
      if (e.ench && e.ench.length) {
        const base = new mc.ItemStack(id, 1);
        const done = enchantStack(p, base, e.ench);
        enchanted++;
        if (e.equip && equipItem(p, e.equip, done)) { equipped++; continue; }
        stacks.push(done);
      } else {
        for (const s of makeStacks(id, e.n || 1)) stacks.push(s);
      }
    } catch (err) {
      skipped.push(short(id));
    }
  }
  const mode = opts.chests === false ? "inv" : opts.chests === true ? (st.deliver === "shulkers" ? "shulkers" : "chests") : st.deliver;
  const r = mode === "shulkers" ? toShulkers(p, stacks) : mode === "chests" ? toChests(p, stacks) : toInventory(p, stacks);
  let msg = "§a[OK] §f" + stacks.length + " stacks";
  if (enchanted) msg += " (" + enchanted + " enchanted" + (equipped ? ", " + equipped + " equipped" : "") + ")";
  if (r.shulkers) msg += " in " + r.shulkers + " shulker box(es) beside you (use 'Collect the shulker boxes')";
  if (r.chests) msg += " in " + r.chests + " chest(s) beside you";
  if (r.dropped) msg += " §e- " + r.dropped + " dropped at your feet (inventory full)";
  notify(p, msg);
  if (skipped.length) {
    say(p, "§7[Terminal] Skipped " + skipped.length + " id(s) not in this game version" + (skipped.length <= 12 ? ": " + skipped.join(", ") : "."));
  }
  return { given: stacks.length, skipped };
}

// ---------- misc ----------
export function modeOf(p) {
  for (const m of ["creative", "survival", "adventure", "spectator"]) {
    try { if (world.getPlayers({ name: p.name, gameMode: m }).length) return m; } catch (e) { /* ignore */ }
  }
  return "creative";
}
export function parseCoords(str) {
  const t = String(str).trim().split(/\s+/);
  if (t.length !== 3) return null;
  const re = /^[~^]?-?\d*\.?\d*$/;
  for (const x of t) if (!re.test(x) || x === "" ) return null;
  return t;
}

// ---------- effect snapshots (used by ghost mode and "remove one effect") ----------
const EFFECT_ALIAS = { hero_of_the_village: "village_hero", jump: "jump_boost", haste: "haste", "instant_health": "instant_health" };
export function effectId(e) {
  let id = "";
  try { id = e.typeId || (e.type && e.type.id) || ""; } catch (x) { /* ignore */ }
  id = String(id).replace("minecraft:", "");
  if (!id) id = String(e.displayName || "").toLowerCase().replace(/[^a-z]+/g, "_").replace(/^_+|_+$/g, "");
  return EFFECT_ALIAS[id] || id;
}
// -> [{id, amp, end (epoch ms, 0 = infinite)}] or null when this game version cannot list effects
export function snapEffects(entity) {
  try {
    if (typeof entity.getEffects !== "function") return null;
    const now = Date.now();
    return entity.getEffects().map((e) => {
      const ticks = e.duration;
      const inf = ticks === undefined || ticks < 0 || ticks > 20 * 1000000;
      return { id: effectId(e), amp: e.amplifier || 0, end: inf ? 0 : now + (ticks / 20) * 1000 };
    }).filter((x) => x.id);
  } catch (e) {
    return null;
  }
}
// re-apply saved effects to a player (skipping ids in `skip`); remaining time is recomputed
export function applyEffects(p, list, skip = []) {
  const now = Date.now();
  let n = 0;
  for (const e of list) {
    if (skip.includes(e.id)) continue;
    let cmds;
    if (!e.end) cmds = effCmds("@s", e.id, e.amp, true);
    else {
      const secs = Math.ceil((e.end - now) / 1000);
      if (secs < 1) continue;
      cmds = effTimed("@s", e.id, secs, e.amp, false);
    }
    for (const c of cmds) { if (runOne(p, c).ok) { n++; break; } }
  }
  return n;
}
export function removeOneEffect(p, id) {
  const snap = snapEffects(p);
  if (!snap) return runOne(p, `effect @s ${id} 0`).ok ? "fallback" : false;
  if (!snap.some((e) => e.id === id)) return "absent";
  runOne(p, "effect @s clear");
  applyEffects(p, snap, [id]);
  return true;
}

// ---------- operator status ----------
// Tries the Script API first, then command spellings. Reports what actually happened.
export function setOperator(p, on) {
  let before;
  try { before = typeof p.isOp === "function" ? p.isOp() : undefined; } catch (e) { before = undefined; }
  if (before === on) return { ok: true, note: on ? "You are already an operator." : "You are already not an operator." };
  let tried = [];
  try { if (typeof p.setOp === "function") { p.setOp(on); tried.push("setOp()"); } } catch (e) { tried.push("setOp() threw: " + errText(e)); }
  let after;
  try { after = typeof p.isOp === "function" ? p.isOp() : undefined; } catch (e) { after = undefined; }
  if (after === on) return { ok: true, note: on ? "You are now an operator." : "Operator removed." };
  const word = on ? "op" : "deop";
  for (const c of [`${word} ${qn(p.name)}`, `${word} @s`, `${word} ${p.name}`]) {
    const r = runOne(p, c);
    tried.push(c + (r.ok ? " (ok)" : " (" + r.err + ")"));
    try { after = typeof p.isOp === "function" ? p.isOp() : undefined; } catch (e) { after = undefined; }
    if (after === on) return { ok: true, note: on ? "You are now an operator." : "Operator removed." };
    if (r.ok && after === undefined) return { ok: true, note: "Command accepted (cannot verify on this game version)." };
  }
  logFail("op/deop " + p.name, tried.join("; "));
  return { ok: false, note: "The game refused to change operator status. Tried: " + tried.join("; ") + ". On a Realm or server, change permissions from the game's own Permissions screen." };
}

// ---------- silent removal of mobs (no drops, no XP) ----------
const BOSSES = ["ender_dragon", "wither", "warden", "elder_guardian"];
export function silentClear(p, opts = {}) {
  const r = { removed: 0, method: "" };
  const dims = opts.allDimensions ? ["overworld", "nether", "the_end"] : [short(p.dimension.id)];
  const q = { families: ["monster"] };
  if (opts.radius) { q.location = p.location; q.maxDistance = opts.radius; }
  let canRemove = true;
  for (const d of dims) {
    let dim;
    try { dim = world.getDimension(d); } catch (e) { continue; }
    let list = [];
    try { list = dim.getEntities(opts.radius && d !== short(p.dimension.id) ? { families: ["monster"] } : q); } catch (e) { list = []; }
    for (const en of list) {
      try {
        if (BOSSES.includes(short(en.typeId))) continue;
        if (typeof en.remove !== "function") { canRemove = false; break; }
        en.remove();
        r.removed++;
      } catch (e) { /* entity already gone */ }
    }
    if (!canRemove) break;
  }
  r.method = "removed";
  if (!canRemove) {
    // Fallback: switch mob loot off for a moment, kill, then switch it back on
    const sel = "@e[family=monster,type=!ender_dragon,type=!wither,type=!warden,type=!elder_guardian" + (opts.radius ? ",r=" + opts.radius : "") + "]";
    runOne(p, "gamerule domobloot false");
    runOne(p, "gamerule doentitydrops false");
    const k = runOne(p, "kill " + sel);
    runOne(p, "kill @e[type=xp_orb" + (opts.radius ? ",r=" + opts.radius : "") + "]");
    runOne(p, "gamerule domobloot true");
    runOne(p, "gamerule doentitydrops true");
    r.method = "killed with loot off";
    r.removed = k.ok ? -1 : 0;
  }
  return r;
}
"""
FILES['scripts/main.js'] = r"""// Terminal v3 - entry point. Right-click the Terminal item (craft: 1 dirt) to open the hub.
// Fallback if the item ever misbehaves: type  /scriptevent terminal:open
import { targetLabel, world, system, st, isAuthorized, say, fail, runPlain, heldItem, heldSlot, giveEntries, OWNER, ACCESS_TAG } from "./lib.js";
import { M, P, C, A, openMenu, openTargetPicker } from "./forms.js";
import {
  gamemodeMenu, teleportMenu, effectsMenu, enchantMenu, xpMenu, healthMenu, inventoryMenu, spawnMenu, activeEnchantLists, goHome, nodeEnch,
} from "./s_player.js";
import { gmAlts } from "./sessions.js";
import { nodeFx, nodeKit, nodeKuAll, nodeRepair, nodeAura, automationMenu, startAuto } from "./auto.js";
import { savePointMenu, startSavePoint } from "./savepoint.js";
import { structuresMenu } from "./structs.js";
import { specialMenu, accessNode, startSpecial, specialAccess } from "./special.js";
import {
  timeMenu, weatherMenu, difficultyMenu, gamerulesMenu, locateMenu, tickingMenu, structureMenu, fogMenu, borderMenu, loadBorder,
} from "./s_world.js";
import { itemsMenu } from "./s_items.js";
import { summonMenu, killMenu, entityToolsMenu } from "./s_entities.js";
import { buildMenu, mediaMenu } from "./s_build.js";
import { ghostMenu, ghostToggleNode } from "./s_ghost.js";
import { searchNode, favoritesMenu } from "./search.js";
import { startLoop, onJoin, rescue, ghostOff, getSession } from "./sessions.js";
import { silentClear, getProp } from "./lib.js";
import { adminMenu, scoreboardMenu, executeMenu, otherMenu, infoMenu } from "./s_admin.js";

let ROOT = null;
function globalFavorites() {
  return M("§e★ Global Favorites  §7(always here)", [
    nodeFx(),
    ghostToggleNode(),
    P("Creative mode", () => [gmAlts("creative", "@s")], { key: "gf_creative" }),
    P("Go home  §7(waypoint named home)", (c) => { goHome(c.player); }, { noRemember: true, key: "gf_home" }),
    nodeKit(),
    nodeKuAll(),
    nodeRepair(),
    nodeAura(),
    P("Survival mode", () => [gmAlts("survival", "@s")], { key: "gf_survival" }),
    nodeEnch("main"),
    nodeEnch("alt"),
    C("Weather: clear", "weather clear", { noTarget: true, key: "gf_clear" }),
    C("Kill all items (dropped items)", "kill @e[type=item]", { noTarget: true, key: "gf_killitems" }),
  ], { title: "Global Favorites", perPlayer: true });
}
function rootMenu() {
  if (ROOT) return ROOT;
  const socials = {
    type: "menu", label: "§9Promotions / Socials", title: "§9Socials & Channels", items: [],
    body: "§fCheck out these YouTube channels!\n\n§eChannel 1: §b@inspiredbyorion\n§eChannel 2: §b@orionplayzgamez\n\n§7https://youtube.com/@inspiredbyorion\n§7https://youtube.com/@orionplayzgamez",
  };
  ROOT = {
    title: "§1Terminal",
    body: (p) => "§bMaster System Control Hub\n§fWelcome, " + p.name + ". Every command, made easy.\n§eActing on: " + targetLabel(p) + " §f(player, kit, effect, enchant and ghost menus use this)",
    items: [
      A((p) => (targetLabel(p) === "Myself" ? "§eAct on: Myself  §f(tap to pick another player / everyone)" : "§cAct on: " + targetLabel(p) + "  §f(tap to change)"), (p, back) => openTargetPicker(p, back), { noIndex: true }),
      globalFavorites(),
      searchNode(() => ROOT),
      favoritesMenu(() => ROOT),
      P((p) => "§fRepeat last action" + (st.last ? " §7(" + String(st.last.label).slice(0, 28) + ")" : ""), (ctx) => {
        if (st.last) st.last.replay(ctx.player);
      }, { noRemember: true, noIndex: true }),
      M("§aPlayer  §7(gamemode, tp, effects, enchants, xp...)", [gamemodeMenu(), ghostMenu(), teleportMenu(), effectsMenu(), enchantMenu(), xpMenu(), healthMenu(), inventoryMenu(), spawnMenu()], { title: "Player", perPlayer: true }),
      M("§6World  §7(time, weather, rules, locate...)", [timeMenu(), weatherMenu(), difficultyMenu(), gamerulesMenu(), locateMenu(), tickingMenu(), structureMenu(), fogMenu(), borderMenu()], { title: "World" }),
      Object.assign(itemsMenu(), { perPlayer: true }),
      automationMenu(),
      savePointMenu(),
      structuresMenu(),
      M("§dSpecial Features  §7(transform, gadgets, tricks, access)", [...specialMenuItems(), accessNode()], { title: "Special Features" }),
      M("§dEntities  §7(summon, kill, ride, loot...)", [summonMenu(), killMenu(), entityToolsMenu()], { title: "Entities" }),
      buildMenu(),
      mediaMenu(),
      M("§8Admin & Scripting  §7(op, scoreboard, execute, raw)", [adminMenu(), scoreboardMenu(), executeMenu(), otherMenu()], { title: "Admin & Scripting" }),
      infoMenu(),
      socials,
    ],
  };
  return ROOT;
}

const specialMenuItems = () => { const sm = specialMenu(); return sm.items; };
export function openTerminal(p) {
  try {
    openMenu(p, rootMenu(), []);
  } catch (e) {
    fail(p, e, "open");
  }
}

// ---------- opening the Terminal ----------
const lastOpen = new Map();
function handleUse(p, item) {
  try {
    if (!p || !item || item.typeId !== "custom:terminal") return;
    const now = system.currentTick;
    const prev = lastOpen.get(p.id);
    if (prev !== undefined && now - prev < 8) return; // itemUse + itemUseOn can both fire for one click
    lastOpen.set(p.id, now);
    if (!isAuthorized(p)) {
      // silent for everyone else, unless the owner let them use Special Features
      if (specialAccess(p)) openMenu(p, specialMenu(), []);
      return;
    }
    openTerminal(p);
  } catch (e) {
    if (p) fail(p, e, "use");
  }
}

try {
  world.afterEvents.itemUse.subscribe((ev) => handleUse(ev.source, ev.itemStack));
} catch (e) { console.warn("[Terminal] itemUse unavailable: " + e); }
try {
  if (world.afterEvents.itemUseOn) world.afterEvents.itemUseOn.subscribe((ev) => handleUse(ev.source, ev.itemStack));
} catch (e) { console.warn("[Terminal] itemUseOn unavailable: " + e); }
try {
  if (system.afterEvents && system.afterEvents.scriptEventReceive) {
    system.afterEvents.scriptEventReceive.subscribe((ev) => {
      const p = ev.sourceEntity;
      if (!p || typeof p.getTags !== "function") return;
      if (ev.id !== "terminal:open" && ev.id !== "terminal:rescue") return;
      if (!isAuthorized(p)) return;
      if (ev.id === "terminal:rescue") { rescue(p); return; }
      openTerminal(p);
    });
  }
} catch (e) { console.warn("[Terminal] scriptEvent unavailable: " + e); }
try {
  world.afterEvents.playerSpawn.subscribe((ev) => {
    if (!ev.initialSpawn) return;
    const p = ev.player;
    system.runTimeout(() => {
      try { onJoin(p); } catch (e) { /* ignore */ }
      if (isAuthorized(p) && getProp("term_hint") !== 0) p.sendMessage("§a[Terminal] Ready. Right-click the Terminal item (craft it from 1 dirt) or type /scriptevent terminal:open");
    }, 60);
  });
} catch (e) { console.warn("[Terminal] playerSpawn unavailable: " + e); }

// chat escape hatch: type !unghost (works in spectator, needs no item or op)
try {
  const ev = world.afterEvents.chatSend;
  if (ev) ev.subscribe((e) => {
    const msg = String(e.message || "").trim().toLowerCase();
    if (msg !== "!unghost" && msg !== "!rescue") return;
    if (!isAuthorized(e.sender)) return;
    rescue(e.sender);
  });
} catch (e) { console.warn("[Terminal] chat escape unavailable: " + e); }

// ---------- background loops ----------
startLoop();
startAuto();
startSavePoint();
startSpecial();
try {
  system.runInterval(() => {
    if (!getProp("term_nightclear")) return;
    const p = world.getPlayers()[0];
    if (p) silentClear(p, { allDimensions: true });
  }, 20);
} catch (e) { console.warn("[Terminal] auto-clear unavailable: " + e); }
const sigs = new Map();
try {
  system.runInterval(() => {
    for (const p of world.getPlayers()) {
      try {
        const lists = activeEnchantLists(p);
        if (!lists.length) { sigs.delete(p.id); continue; }
        const it = heldItem(p);
        if (!it) { sigs.set(p.id, ""); continue; }
        const sig = heldSlot(p) + ":" + it.typeId;
        if (sigs.get(p.id) === sig) continue;
        sigs.set(p.id, sig);
        for (const l of lists) for (const [id, lvl] of l) runPlain(p, "enchant @s " + id + " " + lvl);
      } catch (e) { /* ignore */ }
    }
  }, 10);
} catch (e) { console.warn("[Terminal] enchant loop unavailable: " + e); }

try {
  system.runInterval(() => {
    const b = loadBorder();
    if (!b) return;
    for (const p of world.getPlayers()) {
      try {
        if (p.dimension.id !== "minecraft:overworld") continue;
        const l = p.location;
        const cx = Math.max(b.x - b.r + 1, Math.min(b.x + b.r - 1, l.x));
        const cz = Math.max(b.z - b.r + 1, Math.min(b.z + b.r - 1, l.z));
        if (cx !== l.x || cz !== l.z) {
          p.teleport({ x: cx, y: l.y, z: cz });
          p.onScreenDisplay.setActionBar("§cYou reached the world border");
        }
      } catch (e) { /* ignore */ }
    }
  }, 10);
} catch (e) { console.warn("[Terminal] border loop unavailable: " + e); }

console.warn("[Terminal] v3.0 loaded. Owner: " + OWNER + ", access tag: " + ACCESS_TAG);
"""
FILES['scripts/s_admin.js'] = r"""// Terminal - Admin category: operator tools, scoreboard, execute builder, raw console, other commands, info, settings, diagnostics.
import { COMMAND_REF } from "./data.js";
import {
  mc, world, system, st, say, notify, exec, runPlain, setSilent, errText, heldItem, heldSlot, itemIds, blockIds, entityIds, getProp, setProp,
  resolvePlayers, tryCmd, modeOf, ACCESS_TAG, OWNER, giveEntries, setOperator,
} from "./lib.js";
import { M, P, C, T, A, tgt, ent, txt, num, dd, tog, pick, pos } from "./forms.js";

const TAGS = ["term_ench_main", "term_ench_alt", "term_ench_bane", "term_ench_l3"];

export function adminMenu() {
  return M("§5OP, Permissions & Server", [
    P("Am I an operator?", (c) => { let v; try { v = c.player.isOp(); } catch (e) { v = undefined; } say(c.player, "§e[Terminal] " + (v === undefined ? "This game version cannot report operator status." : v ? "Yes, you are an operator." : "No, you are not an operator.")); }, { noRemember: true }),
    T("Kick a player", [tgt("t", "Player", { def: 3 }), txt("why", "Reason (optional)", "")], (v) => `kick ${v.t}${v.why ? " " + v.why : ""}`, { confirm: (v) => `Kick ${v.t}?` }),
    T("Allowlist", [dd("act", "Action", ["add", "remove", "list", "on", "off", "reload"]), txt("name", "Player name (add/remove)", "")], (v) => { if ((v.act === "add" || v.act === "remove") && !v.name) throw new Error("Type the player name"); return `allowlist ${v.act}${v.name ? " " + v.name : ""}`; }, { feedback: true }),
    T("Grant / revoke Terminal access", [tgt("t", "Player(s)", { def: 3 }), dd("act", "Action", [["Grant access (tag " + ACCESS_TAG + ")", "add"], ["Revoke access", "remove"]])], (v) => `tag ${v.t} ${v.act} ${ACCESS_TAG}`),
    T("Set max players", [num("n", "Max players", 10, { min: 1, max: 1000 })], (v) => `setmaxplayers ${v.n}`),
    T("Transfer a player to another server", [tgt("t", "Player(s)"), txt("host", "Server address", "", { req: true }), num("port", "Port", 19132, { min: 1, max: 65535 })], (v) => `transfer ${v.t} ${v.host} ${v.port}`),
    C("Reload functions / scripts", "reload"),
    C("Show permissions list", "permission list", { feedback: true }),
    C("Show ops list", "ops list", { feedback: true }),
  ], { title: "OP & Server" });
}

export function scoreboardMenu() {
  return M("§6Scoreboard", [
    T("Objectives", [
      dd("act", "Action", ["add", "remove", "list", "setdisplay", "clear display"]), txt("id", "Objective id", "points"), txt("disp", "Display name (add)", ""),
      dd("slot", "Display slot", ["sidebar", "list", "belowname"]), dd("ord", "Sort order", ["(default)", "ascending", "descending"]),
    ], (v) => {
      if (v.act === "add") return `scoreboard objectives add ${v.id} dummy${v.disp ? " " + JSON.stringify(v.disp) : ""}`;
      if (v.act === "remove") return `scoreboard objectives remove ${v.id}`;
      if (v.act === "list") return "scoreboard objectives list";
      if (v.act === "setdisplay") return `scoreboard objectives setdisplay ${v.slot} ${v.id}${v.ord === "(default)" ? "" : " " + v.ord}`;
      return `scoreboard objectives setdisplay ${v.slot}`;
    }, { feedback: true }),
    T("Scores (every option)", [
      dd("act", "Action", ["set", "add", "remove", "reset", "list", "random", "test", "operation"]), txt("t", "Target (selector or fake player name)", "@s", { req: true }), txt("obj", "Objective", "points"),
      num("val", "Value / minimum", 1, { min: -2147483647, max: 2147483647 }), num("max", "Maximum (random / test)", 10, { min: -2147483647, max: 2147483647 }),
      dd("op", "Operation", ["+=", "-=", "*=", "/=", "%=", "=", "<", ">", "><"]), txt("src", "Source target (operation)", "@s"), txt("sobj", "Source objective (operation)", "points"),
    ], (v) => {
      switch (v.act) {
        case "reset": return `scoreboard players reset ${v.t}${v.obj ? " " + v.obj : ""}`;
        case "list": return `scoreboard players list ${v.t}`;
        case "random": return `scoreboard players random ${v.t} ${v.obj} ${v.val} ${v.max}`;
        case "test": return `scoreboard players test ${v.t} ${v.obj} ${v.val} ${v.max}`;
        case "operation": return `scoreboard players operation ${v.t} ${v.obj} ${v.op} ${v.src} ${v.sobj}`;
        default: return `scoreboard players ${v.act} ${v.t} ${v.obj} ${v.val}`;
      }
    }, { feedback: true }),
    C("List all objectives", "scoreboard objectives list", { feedback: true }),
  ], { title: "Scoreboard" });
}

export function executeMenu() {
  return M("§bExecute Builder & Raw Commands", [
    T("Execute (as / at / in / positioned / if ...)", [
      txt("as", "as (selector, optional)", "", { ph: "@e[type=zombie]" }), txt("at", "at (selector, optional)", "", { ph: "@s" }),
      dd("dim", "in dimension", [["(same)", ""], ["overworld", "overworld"], ["nether", "nether"], ["the_end", "the_end"]]),
      txt("posd", "positioned x y z (optional)", ""), txt("rot", "rotated yaw pitch (optional)", ""), dd("align", "align", ["(none)", "x", "y", "z", "xy", "xz", "yz", "xyz"]), dd("anch", "anchored", ["(none)", "eyes", "feet"]),
      dd("ck", "Condition", ["(none)", "if entity", "unless entity", "if block", "unless block", "if score", "unless score"]), txt("ca", "Condition arguments", "", { ph: "@e[r=5,type=zombie]  |  ~ ~-1 ~ stone  |  @s points matches 1.." }),
      txt("cmd", "Command to run (no slash)", "say hi", { req: true }),
    ], (v) => {
      const parts = ["execute"];
      if (v.as) parts.push("as", v.as);
      if (v.at) parts.push("at", v.at);
      if (v.dim) parts.push("in", v.dim);
      if (v.posd) parts.push("positioned", v.posd);
      if (v.rot) parts.push("rotated", v.rot);
      if (v.align !== "(none)") parts.push("align", v.align);
      if (v.anch !== "(none)") parts.push("anchored", v.anch);
      if (v.ck !== "(none)") { if (!v.ca) throw new Error("Type the condition arguments"); parts.push(v.ck, v.ca); }
      parts.push("run", v.cmd.replace(/^\//, ""));
      return parts.join(" ");
    }, { feedback: true }),
    T("Raw command console (any command)", [
      txt("cmd", "Command(s). Separate several with  ;;  (slash optional)", "", { req: true, ph: "give @s diamond 64 ;; time set day" }), num("rep", "Run it this many times", 1, { min: 1, max: 500 }), tog("fb", "Show the game's own output", false),
    ], null, {
      run: (v, c) => {
        const list = v.cmd.split(";;").map((s) => s.trim().replace(/^\//, "")).filter(Boolean);
        const out = [];
        for (let i = 0; i < v.rep; i++) out.push(...list);
        exec(c.player, out, { feedback: v.fb, label: "raw" });
      },
    }),
    P("Repeat my last action", (c) => {
      const l = st.last;
      if (!l) { notify(c.player, "§e[Terminal] Nothing to repeat yet."); return; }
      l.replay(c.player);
    }, { noRemember: true }),
  ], { title: "Execute & Raw" });
}

export function otherMenu() {
  const names = COMMAND_REF.map(([n, u]) => [`${n}  -  ${u}`.slice(0, 90), n]);
  return M("§8Other Commands (the rest)", [
    T("Run any other command with arguments", [
      pick("cmd", "Command (usage shown)", names), txt("args", "Arguments", "", { ph: "see usage above" }), tog("fb", "Show the game's own output", true),
    ], null, { run: (v, c) => { exec(c.player, `${v.cmd}${v.args ? " " + v.args : ""}`, { feedback: v.fb, label: v.cmd }); } }),
    T("Help for a command (/help)", [txt("cmd", "Command name (empty = first page)", "")], (v) => `help${v.cmd ? " " + v.cmd.replace(/^\//, "") : ""}`, { feedback: true }),
    T("Test for entities (/testfor)", [ent("t", "Selector")], (v) => `testfor ${v.t}`, { feedback: true }),
    T("Test for a block (/testforblock)", [pos("pos", "Position"), txt("block", "Block id", "stone", { req: true }), txt("states", "States (optional)", "")], (v) => `testforblock ${v.pos} ${v.block}${v.states ? " " + v.states : ""}`, { feedback: true }),
    T("Compare areas (/testforblocks)", [pos("a", "Begin", "~ ~ ~"), pos("b", "End", "~5 ~5 ~5"), pos("c", "Destination", "~10 ~ ~"), dd("m", "Mode", ["all", "masked"])], (v) => `testforblocks ${v.a} ${v.b} ${v.c} ${v.m}`, { feedback: true }),
    T("Run a function file", [txt("f", "Function path (no .mcfunction)", "", { req: true })], (v) => `function ${v.f}`),
    T("Send a script event", [txt("id", "Event id", "terminal:ping", { req: true }), txt("msg", "Message", "")], (v) => `scriptevent ${v.id}${v.msg ? " " + v.msg : ""}`),
    T("Schedule (delay)", [txt("f", "Function path", "", { req: true }), num("t", "Delay in ticks", 100, { min: 1 })], (v) => `schedule delay add ${v.f} ${v.t}`),
    T("Dialogue (NPC)", [dd("a", "Action", ["open", "change"]), ent("npc", "NPC selector"), tgt("t", "Player"), txt("scene", "Scene tag (optional)", "")], (v) => `dialogue ${v.a} ${v.npc} ${v.t}${v.scene ? " " + v.scene : ""}`),
    T("Immutable world (education)", [tog("on", "Enabled", false)], (v) => `immutableworld ${v.on}`),
    T("Volume areas", [dd("a", "Action", ["list", "remove_all", "add", "remove"]), txt("args", "Arguments", "")], (v) => `volumearea ${v.a}${v.args ? " " + v.args : ""}`, { feedback: true }),
    T("GameTest", [txt("args", "Arguments", "runthis", { req: true })], (v) => `gametest ${v.args}`),
  ], { title: "Other commands" });
}

// ---------- info ----------
function infoText(p) {
  const l = p.location;
  const lines = [
    `§bName:§f ${p.name}`,
    `§bPosition:§f ${l.x.toFixed(1)}, ${l.y.toFixed(1)}, ${l.z.toFixed(1)}`,
    `§bDimension:§f ${p.dimension.id}`,
    `§bGamemode:§f ${modeOf(p)}`,
    `§bTags:§f ${(p.getTags() || []).join(", ") || "(none)"}`,
    `§bOnline:§f ${world.getPlayers().map((x) => x.name).join(", ")}`,
  ];
  try { const it = heldItem(p); lines.push(`§bHolding:§f ${it ? it.typeId + " x" + it.amount : "nothing"} (slot ${heldSlot(p)})`); } catch (e) { /* ignore */ }
  return lines.join("\n");
}

function diagText(p) {
  const rows = [];
  const chk = (name, f) => {
    try { const r = f(); rows.push(`§a[ok]§f ${name}${r !== undefined && r !== true ? " = " + r : ""}`); } catch (e) { rows.push(`§c[FAIL]§f ${name}: ${errText(e)}`); }
  };
  chk("script loaded, you are authorized", () => true);
  chk("runCommand", () => { if (!runPlain(p, "testfor @s")) throw new Error("command failed"); });
  chk("item registry", () => (itemIds() || (() => { throw new Error("unavailable"); })()).length + " items");
  chk("block registry", () => (blockIds() || (() => { throw new Error("unavailable"); })()).length + " blocks");
  chk("entity registry", () => (entityIds() || (() => { throw new Error("unavailable"); })()).length + " entities");
  chk("inventory component", () => p.getComponent("minecraft:inventory").container.size + " slots");
  chk("equippable component (auto-equip armor)", () => { p.getComponent("minecraft:equippable"); });
  chk("held slot", () => heldSlot(p));
  chk("dynamic properties (waypoints, border)", () => { setProp("terminal:diag", "1"); if (getProp("terminal:diag") !== "1") throw new Error("not stored"); });
  chk("teleport()", () => { if (typeof p.teleport !== "function") throw new Error("missing"); });
  chk("getTopmostBlock()", () => { if (typeof p.dimension.getTopmostBlock !== "function") throw new Error("missing"); });
  chk("action bar", () => { if (typeof p.onScreenDisplay.setActionBar !== "function") throw new Error("missing"); });
  chk("scriptEvent (/scriptevent terminal:open)", () => { if (!system.afterEvents.scriptEventReceive) throw new Error("missing"); });
  chk("form types", () => { if (!mc || typeof mc.ItemStack !== "function") throw new Error("ItemStack missing"); });
  chk("enchant command", () => { /* needs a held item */ return "needs a held item to test"; });
  // exact game answers for the commands that matter (send me these if something fails)
  const cmdChk = (cmd) => chk("/" + cmd, () => { const r = tryCmd(p, cmd); if (!r.ok) throw new Error(r.err); });
  for (const c of ["testfor @s", "effect @s speed 1 0 true", "effect @s clear", "tag @s add term_diag", "tag @s remove term_diag", "scoreboard objectives add term_diag dummy", "scoreboard objectives remove term_diag", "function enchant_all", "gamerule sendcommandfeedback false", "setworldspawn ~ ~ ~ foo"]) {
    if (c.startsWith("setworldspawn")) continue; // would change the spawn
    cmdChk(c);
  }
  chk("Player.isOp()", () => { if (typeof p.isOp !== "function") throw new Error("not in this version"); return p.isOp(); });
  chk("Player.setOp()", () => { if (typeof p.setOp !== "function") throw new Error("not in this version"); });
  chk("Entity.getEffects()", () => { if (typeof p.getEffects !== "function") throw new Error("not in this version"); return p.getEffects().length + " active"; });
  chk("Player.getSpawnPoint()", () => { if (typeof p.getSpawnPoint !== "function") throw new Error("not in this version"); const s = p.getSpawnPoint(); return s ? Math.round(s.x) + "," + Math.round(s.z) : "none set"; });
  chk("world.getDefaultSpawnLocation()", () => { if (typeof world.getDefaultSpawnLocation !== "function") throw new Error("not in this version"); const s = world.getDefaultSpawnLocation(); return Math.round(s.x) + "," + Math.round(s.z); });
  chk("chat event (!unghost)", () => { if (!world.afterEvents.chatSend) throw new Error("not in this version"); });
  rows.push("");
  rows.push(`§7Silent mode: ${st.silent ? "on" : "off"}   Delivery: ${st.deliver}   Messages: ${st.notify}`);
  rows.push(`§7Access: owner "${OWNER}" or tag "${ACCESS_TAG}"`);
  return rows.join("\n");
}

export function infoMenu() {
  return M("§3Info, Debug & Settings", [
    { type: "menu", label: "My info (position, mode, tags...)", title: "My info", body: (p) => infoText(p), items: [] },
    { type: "menu", label: "Diagnostics (what works in this game version)", title: "Diagnostics", body: (p) => diagText(p), items: [] },
    { type: "menu", label: "Recent failed commands (exact game messages)", title: "Failed commands", body: () => (st.fails.length ? st.fails.slice().reverse().map((f) => "§c/" + f.cmd + "\n§f   " + f.err).join("\n") : "No failed commands recorded yet."), items: [] },
    { type: "menu", label: "Recent Terminal errors", title: "Errors", body: () => (st.errors.length ? st.errors.join("\n") : "No errors recorded."), items: [] },
    C("List online players", "list", { feedback: true }), C("World seed", "seed", { feedback: true }),
    A((p) => "Silent mode (hide the game's command feedback): " + (st.silent ? "§aON" : "§coff"), (p, back) => { setSilent(p, !st.silent); notify(p, "Silent mode " + (st.silent ? "ON" : "OFF")); back(); }),
    A(() => "Menu after running a command: " + (st.keepOpen ? "§aSTAYS OPEN" : "§eCLOSES"), (p, back) => { st.keepOpen = !st.keepOpen; back(); }),
    A(() => "Private join hint (only you see it): " + (getProp("term_hint") === 0 ? "§coff" : "§aON"), (p, back) => { setProp("term_hint", getProp("term_hint") === 0 ? 1 : 0); back(); }),
    A(() => "Hide Terminal messages from other players: " + (st.quiet ? "§aON" : "§coff"), (p, back) => { st.quiet = !st.quiet; back(); }),
    A(() => "Result messages: " + (st.notify === "bar" ? "ACTION BAR" : "CHAT"), (p, back) => { st.notify = st.notify === "bar" ? "chat" : "bar"; back(); }),
    P("Turn OFF all auto-enchanters", (c) => { for (const t of TAGS) c.player.removeTag(t); notify(c.player, "§e[Terminal] auto-enchanters off"); }),
    P("Forget my last teleport / repeat memory", () => { st.back = null; st.last = null; }),
  ], { title: "Info & Settings" });
}
"""
FILES['scripts/s_build.js'] = r"""// Terminal - Building category (setblock, fill, big fill, clone, shapes) and Audio/Visual/Text category.
import { COMMON_BLOCKS, BIOMES, PARTICLES, SOUNDS, MUSIC_TRACKS, HUD_ELEMENTS, INPUT_PERMS } from "./data.js";
import { notify } from "./lib.js";
import { M, P, C, T, tgt, ent, txt, num, dd, tog, pick, pos } from "./forms.js";

const MODES = [["Replace everything", "replace"], ["Destroy (drops items)", "destroy"], ["Keep (only fill air)", "keep"]];
const FILL_MODES = [["Replace", "replace"], ["Destroy", "destroy"], ["Hollow", "hollow"], ["Outline", "outline"], ["Keep (air only)", "keep"], ["Replace ONLY a chosen block", "only"]];

function toAbs(p, str) {
  const t = str.trim().split(/\s+/);
  if (t.length !== 3) throw new Error("Need 3 coordinates");
  const base = [p.location.x, p.location.y, p.location.z];
  return t.map((s, i) => {
    if (s.startsWith("^")) throw new Error("Local (^) coordinates are not supported here; use ~ or numbers");
    if (s.startsWith("~")) return Math.floor(base[i]) + (s.length > 1 ? Number(s.slice(1)) : 0);
    return Number(s);
  });
}
function volume(a, b) {
  return (Math.abs(a[0] - b[0]) + 1) * (Math.abs(a[1] - b[1]) + 1) * (Math.abs(a[2] - b[2]) + 1);
}

export function fillCmd(v) {
  let c = `fill ${v.a} ${v.b} ${v.block}`;
  if (v.states) c += ` ${v.states}`;
  if (v.mode === "only") {
    if (!v.old) throw new Error("Type the block to replace in 'Only replace this block'");
    return c + ` replace ${v.old}`;
  }
  return c + ` ${v.mode}`;
}

export function buildMenu() {
  const blk = (k = "block", label = "Block", def = 1) => pick(k, label, COMMON_BLOCKS, def);
  return M("§gSetblock, Fill & Builder", [
    C("Diamond block under my feet", "setblock ~ ~-1 ~ diamond_block"),
    C("Platform 11x11 (stone) under me", "fill ~-5 ~-1 ~-5 ~5 ~-1 ~5 stone"),
    C("Platform 21x21 (glass) under me", "fill ~-10 ~-1 ~-10 ~10 ~-1 ~10 glass"),
    C("Clear a 21x21x10 area around me (air)", "fill ~-10 ~ ~-10 ~10 ~10 ~10 air", { confirm: "Remove every block in a 21 x 21 x 10 box starting at your feet?" }),
    C("Glass safe-room around me (hollow 7x5x7)", "fill ~-3 ~-1 ~-3 ~3 ~4 ~3 glass hollow"),
    C("Water pool 9x9 under me", "fill ~-4 ~-2 ~-4 ~4 ~-1 ~4 water"),
    C("Lava pool 9x9 under me", "fill ~-4 ~-2 ~-4 ~4 ~-1 ~4 lava", { confirm: "Place a lava pool under you?" }),
    C("Remove water/lava around me (r=10)", ["fill ~-10 ~-10 ~-10 ~10 ~10 ~10 air replace water", "fill ~-10 ~-10 ~-10 ~10 ~10 ~10 air replace lava"]),
    C("Light up the area (light blocks level 15 at my feet)", ["setblock ~ ~ ~ light_block_15", "setblock ~ ~ ~ light_block"]),
    T("Setblock (every option)", [
      pos("pos", "Position"), blk(), txt("states", "Block states (optional)", "", { ph: "[\"color\"=\"red\"]" }), dd("mode", "If a block is already there", MODES),
    ], (v) => `setblock ${v.pos} ${v.block}${v.states ? " " + v.states : ""} ${v.mode}`),
    T("Fill (every option)", [
      pos("a", "Corner 1", "~-5 ~-1 ~-5"), pos("b", "Corner 2", "~5 ~3 ~5"), blk(), txt("states", "Block states (optional)", ""),
      dd("mode", "Mode", FILL_MODES), txt("old", "Only replace this block (mode 'Replace ONLY')", "", { ph: "dirt" }),
    ], fillCmd),
    T("BIG fill (auto-splits areas over 32,768 blocks)", [
      pos("a", "Corner 1", "~-40 ~-5 ~-40"), pos("b", "Corner 2", "~40 ~20 ~40"), blk(), dd("mode", "Mode", [["Replace", "replace"], ["Destroy", "destroy"], ["Keep", "keep"]]),
    ], null, {
      run: (v, c) => {
        const A = toAbs(c.player, v.a), B = toAbs(c.player, v.b);
        const lo = [0, 1, 2].map((i) => Math.min(A[i], B[i])), hi = [0, 1, 2].map((i) => Math.max(A[i], B[i]));
        const out = [];
        for (let x = lo[0]; x <= hi[0]; x += 32) for (let y = lo[1]; y <= hi[1]; y += 32) for (let z = lo[2]; z <= hi[2]; z += 32) {
          out.push(`fill ${x} ${y} ${z} ${Math.min(x + 31, hi[0])} ${Math.min(y + 31, hi[1])} ${Math.min(z + 31, hi[2])} ${v.block} ${v.mode}`);
          if (out.length > 3000) throw new Error("Area too large (more than 3000 pieces)");
        }
        return out;
      },
      confirm: (v) => `Fill a big area with ${v.block}? This can overwrite a lot of your world.`,
    }),
    T("Platform / floor under me", [blk(), num("r", "Radius", 5, { min: 1, max: 50 }), num("t", "Thickness", 1, { min: 1, max: 20 }), num("off", "Height offset (-1 = just under feet)", -1)], (v) => `fill ~-${v.r} ~${v.off} ~-${v.r} ~${v.r} ~${v.off - v.t + 1} ~${v.r} ${v.block}`),
    T("Hollow box / room around me", [blk("block", "Wall block", 8), num("w", "Half-width", 5, { min: 1, max: 50 }), num("h", "Height", 4, { min: 1, max: 60 }), num("d", "Half-depth", 5, { min: 1, max: 50 }), tog("floor", "Include floor", true)], (v) => `fill ~-${v.w} ${v.floor ? "~-1" : "~"} ~-${v.d} ~${v.w} ~${v.h} ~${v.d} ${v.block} hollow`),
    T("Sphere / dome around me (script)", [blk("block", "Block", 8), num("r", "Radius (up to 16)", 6, { min: 2, max: 16 }), tog("hollow", "Hollow shell", true), tog("half", "Top half only (dome)", false)], (v, c) => {
      const base = toAbs(c.player, "~ ~ ~");
      const out = [];
      const r = v.r;
      for (let x = -r; x <= r; x++) for (let y = v.half ? 0 : -r; y <= r; y++) for (let z = -r; z <= r; z++) {
        const d = Math.sqrt(x * x + y * y + z * z);
        if (d > r + 0.3) continue;
        if (v.hollow && d < r - 1) continue;
        out.push(`setblock ${base[0] + x} ${base[1] + y} ${base[2] + z} ${v.block}`);
      }
      if (out.length > 4000) throw new Error("Too many blocks (" + out.length + "). Use a smaller radius or hollow.");
      return out;
    }, { confirm: (v) => (v.r > 10 && !v.hollow ? "Large solid sphere: this places a lot of blocks." : null) }),
    T("Clone an area", [
      pos("a", "Source corner 1", "~ ~ ~"), pos("b", "Source corner 2", "~5 ~5 ~5"), pos("dest", "Destination (lower corner)", "~10 ~ ~"),
      dd("mask", "Which blocks", [["All", "replace"], ["Skip air (masked)", "masked"]]), dd("clone", "Mode", [["Normal", "normal"], ["Force (overlapping)", "force"], ["Move (delete original)", "move"]]),
    ], (v) => `clone ${v.a} ${v.b} ${v.dest} ${v.mask} ${v.clone}`),
    T("Fill biome", [pos("a", "Corner 1", "~-16 ~-16 ~-16"), pos("b", "Corner 2", "~16 ~16 ~16"), pick("biome", "Biome", BIOMES), txt("rep", "Only replace this biome (optional)", "")],
      (v) => `fillbiome ${v.a} ${v.b} ${v.biome}${v.rep ? " replace " + v.rep : ""}`),
  ], { title: "Builder" });
}

// ---------- Audio / Visual / Text ----------
export function mediaMenu() {
  return M("§9Sound, Particles, Titles & Chat", [
    M("Particles", [
      C("Totem burst on me", "particle minecraft:totem_particle ~ ~1 ~"), C("Hearts on me", "particle minecraft:heart_particle ~ ~2 ~"), C("Explosion visual on me", "particle minecraft:huge_explosion_emitter ~ ~ ~"),
      T("Particle (every option)", [pick("p", "Particle", PARTICLES), pos("pos", "Position", "~ ~1 ~"), num("n", "Repeat (times)", 1, { min: 1, max: 200 })], (v) => Array.from({ length: v.n }, () => `particle ${v.p} ${v.pos}`)),
    ], { title: "Particles" }),
    M("Sounds & music", [
      C("Level-up sound", "playsound random.levelup @s"), C("Thunder", "playsound ambient.weather.thunder @a"), C("Totem pop", "playsound random.totem @s"), C("Wither spawn (everyone)", "playsound mob.wither.spawn @a"),
      C("Stop ALL sounds for me", "stopsound @s"), C("Stop all music", "music stop 1"),
      T("Playsound (every option)", [
        pick("snd", "Sound", SOUNDS), tgt("t", "Who hears it", { def: 1 }), pos("pos", "Position", "~ ~ ~"), num("vol", "Volume", 1, { min: 0, float: true }), num("pitch", "Pitch (0-256)", 1, { min: 0, max: 256, float: true }),
        num("minv", "Minimum volume", 0, { min: 0, float: true }),
      ], (v) => `playsound ${v.snd} ${v.t} ${v.pos} ${v.vol} ${v.pitch} ${v.minv}`),
      T("Stop a sound", [tgt("t", "Who", { def: 1 }), txt("snd", "Sound (empty = all)", "")], (v) => `stopsound ${v.t}${v.snd ? " " + v.snd : ""}`),
      T("Music (every option)", [
        dd("act", "Action", ["play", "queue", "stop", "volume"]), pick("trk", "Track", MUSIC_TRACKS), num("vol", "Volume (0-1)", 1, { min: 0, max: 1, float: true }),
        num("fade", "Fade seconds", 1, { min: 0, float: true }), dd("rep", "Repeat", ["play_once", "loop"]),
      ], (v) => (v.act === "stop" ? `music stop ${v.fade}` : v.act === "volume" ? `music volume ${v.vol}` : `music ${v.act} ${v.trk} ${v.vol} ${v.fade} ${v.rep}`)),
    ], { title: "Sound" }),
    M("Titles & messages", [
      P("Announce: WELCOME title to everyone + sound", () => ["title @a times 10 60 20", "title @a title §aWELCOME TO THE SERVER!", "playsound random.levelup @a"]),
      C("Clear titles", "title @a clear"), C("Reset title settings", "title @a reset"),
      T("Title / subtitle / action bar", [
        tgt("t", "Who sees it", { def: 1 }), dd("type", "Type", ["title", "subtitle", "actionbar"]), txt("text", "Text (use the section sign for colors)", "§aHello!", { req: true }),
        num("fi", "Fade in ticks (optional)", "", { min: 0 }), num("stay", "Stay ticks (optional)", "", { min: 0 }), num("fo", "Fade out ticks (optional)", "", { min: 0 }),
      ], (v) => {
        const out = [];
        if (v.fi !== "" || v.stay !== "" || v.fo !== "") out.push(`title ${v.t} times ${v.fi === "" ? 10 : v.fi} ${v.stay === "" ? 70 : v.stay} ${v.fo === "" ? 20 : v.fo}`);
        out.push(`title ${v.t} ${v.type} ${v.text}`);
        return out;
      }),
      T("Raw text (titleraw / tellraw)", [tgt("t", "Who", { def: 1 }), dd("k", "Show as", ["tellraw", "titleraw title", "titleraw subtitle", "titleraw actionbar"]), txt("text", "Text", "", { req: true })],
        (v) => `${v.k} ${v.t} ${JSON.stringify({ rawtext: [{ text: v.text }] })}`),
      T("Say (as server) / me", [dd("k", "Command", ["say", "me"]), txt("text", "Message", "", { req: true })], (v) => `${v.k} ${v.text}`),
      T("Private message (/msg)", [tgt("t", "To"), txt("text", "Message", "", { req: true })], (v) => `msg ${v.t} ${v.text}`),
    ], { title: "Titles" }),
    M("HUD & input permissions", [
      C("Hide my whole HUD", "hud @s hide"), C("Reset my HUD", "hud @s reset"),
      T("HUD (choose elements)", [tgt("t", "Player(s)"), dd("act", "Action", ["hide", "reset"]), ...HUD_ELEMENTS.map((e) => tog(e, e, false))], (v) => {
        const els = HUD_ELEMENTS.filter((e) => v[e]);
        return `hud ${v.t} ${v.act}${els.length ? " " + els.join(" ") : ""}`;
      }),
      T("Input permissions (freeze / restrict a player)", [tgt("t", "Player(s)"), pick("perm", "Permission", INPUT_PERMS), dd("en", "State", ["disabled", "enabled"])], (v) => `inputpermission set ${v.t} ${v.perm} ${v.en}`),
      C("Freeze me (movement + camera disabled)", ["inputpermission set @s movement disabled", "inputpermission set @s camera disabled"], { confirm: "Disable your own movement and camera? Use 'Unfreeze' to undo." }),
      C("Unfreeze me", ["inputpermission set @s movement enabled", "inputpermission set @s camera enabled"]),
      T("Query an input permission", [tgt("t", "Player"), pick("perm", "Permission", INPUT_PERMS)], (v) => `inputpermission query ${v.t} ${v.perm}`, { feedback: true }),
    ], { title: "HUD" }),
  ], { title: "Sound, Visual & Text" });
}
"""
FILES['scripts/s_entities.js'] = r"""// Terminal - Entities category: summon, kill, ride, tags, events, loot, animations, fun presets.
import { ENTITIES, MOBS, HOSTILES, LOOT_TABLES } from "./data.js";
import { entityIds, short, qn, silentClear, notify, getProp, setProp } from "./lib.js";
import { M, P, C, T, A, tgt, ent, txt, num, dd, tog, pick, pos } from "./forms.js";

function entityList() {
  const reg = entityIds();
  if (!reg) return ENTITIES;
  const have = new Set(reg.map(short));
  const known = ENTITIES.filter((e) => have.has(e));
  const extra = [...have].filter((e) => !ENTITIES.includes(e) && e !== "player").sort();
  return [...known, ...extra];
}

const withRadius = (sel, r) => {
  if (r === "" || r === undefined) return sel;
  if (sel.endsWith("]")) return sel.slice(0, -1) + `,r=${r}]`;
  if (sel.startsWith("@")) return `${sel}[r=${r}]`;
  return sel;
};

const around = (n, spread, f) => Array.from({ length: n }, (_, i) => {
  const a = (i / n) * Math.PI * 2;
  return f(`~${(Math.cos(a) * spread).toFixed(1)}`, `~${(Math.sin(a) * spread).toFixed(1)}`, i);
});

export function summonMenu() {
  return M("§dSummon", [
    C("Lightning bolt at me", "summon lightning_bolt ~ ~ ~"),
    C("Lightning on EVERY player", "execute as @a at @s run summon lightning_bolt ~ ~ ~", { confirm: "Strike every player with lightning?" }),
    P("Lightning storm around me (12 bolts)", () => around(12, 8, (x, z) => `summon lightning_bolt ${x} ~ ${z}`)),
    P("Fireworks show (16 rockets around me)", () => around(16, 5, (x, z) => `summon fireworks_rocket ${x} ~1 ${z}`)),
    P("Primed TNT x10 above me", () => Array.from({ length: 10 }, () => "summon tnt ~ ~5 ~"), { confirm: "Summon 10 primed TNT 5 blocks above you? They explode shortly." }),
    C("Charged creeper next to me", "summon creeper ~2 ~ ~ 0 0 minecraft:become_charged"),
    P("Iron golem guards x4 around me", () => around(4, 3, (x, z) => `summon iron_golem ${x} ~ ${z}`)),
    P("Villager trade hall x6", () => around(6, 3, (x, z) => `summon villager_v2 ${x} ~ ${z}`)),
    C("Wandering trader", "summon wandering_trader ~ ~ ~"),
    P("Zoo: one of every passive mob", () => MOBS.filter((m) => !HOSTILES.includes(m) && !["wither", "ender_dragon", "elder_guardian", "warden"].includes(m)).map((m) => `summon ${m} ~ ~ ~`), { confirm: "Summon one of every passive mob at your position?" }),
    P("Monster mash: one of every hostile mob (not bosses)", () => HOSTILES.filter((m) => !["wither", "ender_dragon", "elder_guardian", "warden"].includes(m)).map((m) => `summon ${m} ~ ~ ~5`), { confirm: "Summon every hostile mob near you? This is dangerous in survival." }),
    C("Wither", "summon wither ~ ~ ~5", { confirm: "Summon a Wither?" }),
    C("Ender dragon", "summon ender_dragon ~ ~10 ~", { confirm: "Summon an Ender Dragon?" }),
    C("Warden", "summon warden ~ ~ ~5", { confirm: "Summon a Warden?" }),
    T("Summon (every option)", [
      pick("type", "Entity", entityList()), num("n", "How many", 1, { min: 1, max: 200 }), pos("pos", "Position"),
      txt("name", "Name tag (optional)", ""), txt("event", "Spawn event (optional, e.g. minecraft:entity_born)", ""),
      num("yaw", "Rotation yaw (optional)", "", { float: true }), num("pitch", "Rotation pitch (optional)", "", { float: true }),
    ], (v) => {
      const out = [];
      for (let i = 0; i < v.n; i++) {
        if (v.event || v.yaw !== "" || v.pitch !== "") out.push(`summon ${v.type} ${v.pos} ${v.yaw === "" ? 0 : v.yaw} ${v.pitch === "" ? 0 : v.pitch}${v.event ? " " + v.event : " minecraft:entity_spawned"}${v.name ? " " + qn(v.name) : ""}`);
        else if (v.name) out.push(`summon ${v.type} ${qn(v.name)} ${v.pos}`);
        else out.push(`summon ${v.type} ${v.pos}`);
      }
      return out;
    }, { confirm: (v) => (v.n >= 50 ? `Summon ${v.n} x ${v.type}?` : null) }),
  ], { title: "Summon" });
}

export function killMenu() {
  const report = (p, r, where) => notify(p, r.removed < 0 ? `§a[OK] §fhostile mobs cleared ${where} (${r.method})` : `§a[OK] §fremoved ${r.removed} hostile mob${r.removed === 1 ? "" : "s"} ${where} - no drops, no XP`);
  return M("§4Kill & Entity Utility", [
    P("§bClear ALL hostile mobs: no drops, no XP (night cleanup)", (c) => { report(c.player, silentClear(c.player, { allDimensions: true }), "everywhere"); }),
    P("§bClear hostile mobs within 64 blocks: no drops, no XP", (c) => { report(c.player, silentClear(c.player, { radius: 64 }), "nearby"); }),
    T("Clear hostile mobs - no drops, no XP (choose)", [
      num("r", "Radius in blocks (empty = whole dimension)", "", { min: 1 }), tog("all", "Every dimension", false),
    ], null, { run: (v, c) => { report(c.player, silentClear(c.player, { radius: v.r === "" ? 0 : v.r, allDimensions: v.all }), "as asked"); } }),
    A(() => "Auto-clear hostile mobs every second (no drops, no XP): " + (getProp("term_nightclear") ? "§aON" : "§coff"), (p, back) => {
      setProp("term_nightclear", getProp("term_nightclear") ? 0 : 1);
      notify(p, getProp("term_nightclear") ? "§a[Terminal] Mobs will be removed silently as they spawn." : "§e[Terminal] Auto-clear off.");
      back();
    }),
    C("Kill all hostile mobs", "kill @e[family=monster]"),
    C("Clear all dropped items", "kill @e[type=item]"),
    C("Clear all XP orbs", "kill @e[type=xp_orb]"),
    C("Clear all arrows", "kill @e[type=arrow]"),
    C("Clear all primed TNT", "kill @e[type=tnt]"),
    C("Kill hostiles within 30 blocks", "kill @e[family=monster,r=30]"),
    C("Kill everything non-player within 30 blocks", "kill @e[type=!player,r=30]"),
    P("Kill ALL non-player entities", () => "kill @e[type=!player]", { confirm: "Kill EVERY non-player entity in loaded chunks (pets, villagers, armor stands...)?" }),
    P("Kill every OTHER player", (c) => "kill @a[name=!" + qn(c.player.name) + "]", { confirm: "Kill every other player?" }),
    T("Kill (every option)", [
      ent("t", "Target"), dd("flt", "Filter", [["No extra filter", ""], ["Only hostile mobs", "family=monster"], ["Only items", "type=item"], ["Only XP orbs", "type=xp_orb"], ["Only non-players", "type=!player"]]),
      num("r", "Only within this radius (blocks, optional)", "", { min: 1 }), txt("type", "Only this entity type (optional)", "", { ph: "zombie" }),
    ], (v) => {
      let sel = v.t;
      const f = [];
      if (v.flt) f.push(v.flt);
      if (v.type) f.push(`type=${v.type}`);
      if (f.length) sel = sel.startsWith("@") ? (sel.endsWith("]") ? sel.slice(0, -1) + "," + f.join(",") + "]" : `${sel}[${f.join(",")}]`) : sel;
      return `kill ${withRadius(sel, v.r)}`;
    }, { confirm: (v) => (/^@(e|a)/.test(v.t) && !v.flt && !v.type && v.r === "" ? `Kill ${v.t} with no filter?` : null) }),
  ], { title: "Kill" });
}

export function entityToolsMenu() {
  return M("§3Ride, Tags, Events & Loot", [
    T("Ride (every option)", [
      dd("act", "Action", [["Riders get on the ride", "start_riding"], ["Riders get off", "stop_riding"], ["Remove everyone riding this", "evict_riders"], ["Summon a rider on this", "summon_rider"], ["Summon a ride for these", "summon_ride"]]),
      ent("a", "Riders / (for evict & summon_rider: the ride)"), ent("b", "The ride (start riding only)", { def: 3 }),
      pick("type", "Entity type to summon", ["horse", "pig", "strider", "camel", "boat", "minecart", "skeleton", "zombie", "villager_v2", "llama", "donkey", "mule"]),
      dd("tp", "Teleport (start riding)", [["Teleport the ride to the rider", "teleport_ride"], ["Teleport the rider to the ride", "teleport_rider"]]), dd("fill", "If full", [["Fill if possible", "if_possible"], ["Just ride", "fill"]]),
    ], (v) => {
      if (v.act === "start_riding") return `ride ${v.a} start_riding ${v.b} ${v.tp} ${v.fill}`;
      if (v.act === "stop_riding") return `ride ${v.a} stop_riding`;
      if (v.act === "evict_riders") return `ride ${v.a} evict_riders`;
      if (v.act === "summon_rider") return `ride ${v.a} summon_rider ${v.type}`;
      return `ride ${v.a} summon_ride ${v.type}`;
    }),
    T("Tags (add / remove / list)", [ent("t", "Target"), dd("act", "Action", ["add", "remove", "list"]), txt("name", "Tag", "", { ph: "vip" })], (v) => { if (v.act !== "list" && !v.name) throw new Error("Type the tag name"); return v.act === "list" ? `tag ${v.t} list` : `tag ${v.t} ${v.act} ${v.name}`; }, { feedback: true }),
    T("Trigger an entity event", [ent("t", "Target"), txt("ev", "Event name", "minecraft:entity_born", { req: true })], (v) => `event entity ${v.t} ${v.ev}`),
    T("Play an animation", [ent("t", "Target"), txt("anim", "Animation id", "animation.player.sleeping", { req: true }), txt("next", "Next state (optional)", "")], (v) => `playanimation ${v.t} ${v.anim}${v.next ? " " + v.next : ""}`),
    T("Loot (every option)", [
      dd("to", "Deliver to", [["Give to player", "give"], ["Spawn in world", "spawn"], ["Insert into container", "insert"]]), tgt("t", "Player (for give)"), pos("pos", "Position (spawn / insert)"),
      dd("src", "Source", [["Loot table", "loot"], ["Mob kill", "kill"], ["Mine a block", "mine"]]), pick("table", "Loot table", LOOT_TABLES), ent("kt", "Entity (for 'mob kill')", { def: 3 }), pos("mpos", "Block position (for 'mine')"),
    ], (v) => {
      const dest = v.to === "give" ? `give ${v.t}` : `${v.to} ${v.pos}`;
      const src = v.src === "loot" ? `loot ${v.table}` : v.src === "kill" ? `kill ${v.kt}` : `mine ${v.mpos}`;
      return `loot ${dest} ${src}`;
    }),
  ], { title: "Entity tools" });
}
"""
FILES['scripts/s_ghost.js'] = r"""// Terminal - Ghost Mode menu (ghost, timed ghost, haunt, destinations, settings).
import { world, say, notify, resolvePlayers, short } from "./lib.js";
import { M, P, T, A, tgt, txt, num, dd, tog, pos } from "./forms.js";
import {
  cfg, patchCfg, destinations, worldSpawn, ghostOn, ghostOff, hauntStart, hauntEnd, isGhost, status, rescue, getSession, startTimedMode,
} from "./sessions.js";

const DIMS = [["Overworld", "overworld"], ["Nether", "nether"], ["The End", "the_end"]];
const r1 = (n) => Math.round(n * 10) / 10;

function destinationsMenu() {
  return {
    type: "menu", label: "Destinations (where flying ends Ghost Mode)", title: "Ghost destinations",
    body: (p) => {
      const c = cfg();
      const spot = c.precise ? (c.area === 0 ? "exact block" : `${c.area * 2 + 1}x${c.area * 2 + 1} blocks`) + (c.matchY ? `, height within ${c.yTol}` : ", any height") : `within ${c.radius} blocks`;
      return `Fly to a destination and stay on the spot (${spot}) for ${c.dwell}s to end Ghost Mode (and spectator). Passing by, or starting nearby, does nothing until you have left and come back.\n\nWith none saved, the world spawn is used so you can never get stuck.\n\nActive now:\n` +
        destinations(p).map((d) => `- ${d.n || "spot"}: ${r1(d.x)}, ${r1(d.z)} (${d.d})${d.src === "fallback" ? "  [could not read the real world spawn - using 0,0]" : ""}${!d.src && (d.matchY !== undefined ? d.matchY : cfg().matchY) ? " height " + r1(d.y) : ""}`).join("\n");
    },
    items: () => {
      const c = cfg();
      const out = [
        P("Add my current position", (x) => {
          const l = x.player.location;
          const n = "Spot " + (c.dests.length + 1);
          patchCfg({ dests: [...c.dests, { n, x: r1(l.x), y: r1(l.y), z: r1(l.z), d: short(x.player.dimension.id) }] });
          notify(x.player, "§a[Terminal] Destination added: " + n);
        }, { noRemember: true }),
        T("Add coordinates", [
          txt("name", "Name", "Spot", {}), pos("p", "Position (x y z, numbers only)", "0 100 0"), dd("d", "Dimension", DIMS),
          tog("matchY", "Height must match too", true),
        ], null, {
          noRemember: true,
          run: (v, x) => {
            const t = v.p.split(/\s+/).map(Number);
            if (t.some((n) => !isFinite(n)) || /[~^]/.test(v.p)) throw new Error("Use plain numbers, e.g. 0 100 0 (no ~)");
            patchCfg({ dests: [...cfg().dests, { n: v.name || "Spot", x: t[0], y: t[1], matchY: v.matchY, z: t[2], d: v.d }] });
            notify(x.player, "§a[Terminal] Destination added: " + (v.name || "Spot"));
          },
        }),
      ];
      if (c.dests.length) {
        out.push(T("Remove a destination", [dd("which", "Destination", c.dests.map((d, i) => [`${d.n || "spot"} (${r1(d.x)}, ${r1(d.z)})`, i]))], null, {
          noRemember: true,
          run: (v, x) => { const l = cfg().dests.slice(); l.splice(v.which, 1); patchCfg({ dests: l }); notify(x.player, "§e[Terminal] Destination removed."); },
        }));
        out.push(P("Reset to world spawn only", (x) => { patchCfg({ dests: [] }); notify(x.player, "§e[Terminal] Back to the world spawn default."); }, { noRemember: true }));
      }
      return out;
    },
  };
}

function settingsMenu() {
  return {
    type: "menu", label: "Ghost settings", title: "Ghost settings", items: () => {
      const c = cfg();
      return [
        A(`Destinations also end plain/timed spectator: ${c.endSpectator ? "§aON" : "§coff"}`, (p, back) => { patchCfg({ endSpectator: !c.endSpectator }); back(); }),
        T(`Arrival: stay inside for ${c.dwell}s`, [num("w", "Seconds you must stay inside the radius", c.dwell, { min: 0, max: 60, float: true })], null, {
          noRemember: true, run: (v, x) => { patchCfg({ dwell: v.w }); notify(x.player, "§a[Terminal] Dwell " + v.w + "s"); },
        }),
        A(`When I relog as a ghost: ${c.relog === "keep" ? "§aKEEP ghost mode" : "§eRESTORE me (end ghost)"}`, (p, back) => { patchCfg({ relog: c.relog === "keep" ? "restore" : "keep" }); back(); }),
        A(`Destinations need the precise spot: ${c.precise ? "§aON" : "§coff (loose radius)"}`, (p, back) => { patchCfg({ precise: !c.precise }); back(); }),
        T(`Precise spot size: ${c.area === 0 ? "exact block" : c.area * 2 + 1 + "x" + (c.area * 2 + 1)}`, [num("a", "Half-width in blocks (0 = exact block, 1 = 3x3, 2 = 5x5...)", c.area, { min: 0, max: 20 }), num("ty", "Height tolerance in blocks (when height is matched)", c.yTol, { min: 0, max: 50 })], null, {
          noRemember: true, run: (v, x) => { patchCfg({ area: v.a, yTol: v.ty }); notify(x.player, "§a[Terminal] Precise spot " + (v.a * 2 + 1) + "x" + (v.a * 2 + 1) + ", height tolerance " + v.ty); },
        }),
        A(`Destinations match height by default: ${c.matchY ? "§aON" : "§coff"}`, (p, back) => { patchCfg({ matchY: !c.matchY }); back(); }),
        T(`Loose arrival radius: ${c.radius} blocks (used when precise is off, and for world spawn)`, [num("r", "Radius in blocks", c.radius, { min: 1, max: 500 })], null, {
          noRemember: true, run: (v, x) => { patchCfg({ radius: v.r }); notify(x.player, "§a[Terminal] Arrival radius " + v.r); },
        }),
        T(`Ghost speed level: ${c.speed}`, [num("s", "Speed amplifier (0-20)", c.speed, { min: 0, max: 20 })], null, {
          noRemember: true, run: (v, x) => { patchCfg({ speed: v.s }); notify(x.player, "§a[Terminal] Ghost speed " + v.s); },
        }),
        A(`Fallback mode when none can be restored: ${c.retMode}`, (p, back) => {
          const order = ["creative", "survival", "adventure"];
          patchCfg({ retMode: order[(order.indexOf(c.retMode) + 1) % 3] });
          back();
        }),
      ];
    },
  };
}

export const ghostToggleNode = () => P((p) => (isGhost(p) ? "§aGhost Mode: ON  §f(tap = turn OFF)" : "§bGhost Mode: off  §f(tap = turn ON)"), (c) => { if (isGhost(c.player)) ghostOff(c.player, "manual"); else ghostOn(c.player, 0); }, { noRemember: true, key: "ghost_toggle" });
export function ghostMenu() {
  return M("§bGhost Mode  §7(invisible + night vision + speed + spectator)", [
    P((p) => (isGhost(p) ? "§aGhost Mode: ON  §f(tap = turn OFF)" : "§bGhost Mode: off  §f(tap = turn ON)"), (c) => { if (isGhost(c.player)) ghostOff(c.player, "manual"); else ghostOn(c.player, 0); }, { noRemember: true, key: "ghost_toggle" }),
    T("Turn Ghost Mode ON with a timer", [num("secs", "Seconds as a ghost", 60, { min: 1, max: 86400, req: true })], null, {
      noRemember: true, run: (v, c) => { ghostOn(c.player, v.secs); },
    }),
    P("§cTurn Ghost Mode OFF now", (c) => { if (!ghostOff(c.player, "manual") && !rescue(c.player)) notify(c.player, "§e[Terminal] You are not a ghost."); }, { noRemember: true }),
    T("§5Haunt a player (go to them, then come back)", [
      tgt("t", "Player to haunt", { def: 5, sub: true }), num("secs", "Seconds before you return", 60, { min: 1, max: 3600, req: true }),
      tog("end", "End Ghost Mode when you return", true),
    ], null, {
      noRemember: true,
      run: (v, c) => {
        const found = (resolvePlayers(c.player, v.t) || []).filter((x) => x.name !== c.player.name)[0];
        if (!found) throw new Error("Pick another online player to haunt.");
        if (!found) throw new Error("Pick another online player to haunt.");
        hauntStart(c.player, found.name, v.secs, v.end);
      },
    }),
    P("§5End my haunt now (return to where I started)", (c) => { if (!hauntEnd(c.player, "manual")) notify(c.player, "§e[Terminal] You are not haunting anyone."); }, { noRemember: true }),
    destinationsMenu(),
    settingsMenu(),
    { type: "menu", label: "Ghost status", title: "Ghost status", body: (p) => status(p) + "\n\nEscape hatches if you ever get stuck:\n- fly to a destination and hold still\n- type  !unghost  in chat\n- /scriptevent terminal:rescue", items: [] },
  ], { title: "Ghost Mode", body: "§7Original effects and gamemode are saved when you start and restored when you finish." });
}
"""
FILES['scripts/s_items.js'] = r"""// Terminal - Items category: item finder (searches the game's real registry), give, kits, loot.
import { ui, itemIds, blockIds, short, giveEntries, say } from "./lib.js";
import { showForm, M, T, A, tgt, txt, num, dd } from "./forms.js";
import { kitsMenu } from "./kits.js";

function finder(p, back, openSub) {
  const ids = itemIds();
  if (!ids) {
    say(p, "§e[Terminal] The item registry is not available in this game version. Use 'Give (every option)' and type the id.");
    back();
    return;
  }
  const form = new ui.ModalFormData().title("Item Finder")
    .textField("Search (part of the id; several words must all match)", "diamond sword", "")
    .toggle("Only blocks (placeable)", false);
  showForm(p, form, (res) => {
    const q = String(res.formValues[0] || "").toLowerCase().trim().split(/\s+/).filter(Boolean);
    const blocksOnly = !!res.formValues[1];
    let pool = ids;
    if (blocksOnly) {
      const bs = new Set(blockIds() || []);
      pool = ids.filter((i) => bs.has(i));
    }
    pool = pool.map(short);
    const hits = pool.filter((id) => q.every((w) => id.includes(w))).sort();
    if (!hits.length) {
      say(p, "§e[Terminal] No item matches that search.");
      back();
      return;
    }
    const shown = hits.slice(0, 80);
    openSub({
      title: "Results: " + shown.length + (hits.length > 80 ? " of " + hits.length : ""),
      body: hits.length > 80 ? "More than 80 matches - narrow your search." : "Tap an item to choose how many to get.",
      items: shown.map((id) => T(id, [num("n", "Amount", 64, { min: 1, max: 2000 })], null, {
        title: id,
        run: (v, c) => { giveEntries(c.player, [{ id, n: v.n }], { label: "give " + id, chests: false }); },
      })),
    });
  });
}

export function itemsMenu() {
  return M("§cItems, Kits & Give", [
    kitsMenu(),
    A("§eItem Finder (search every item in the game)", finder),
    T("Give (every option)", [
      tgt("t", "Player(s)"), txt("item", "Item id", "diamond", { req: true, ph: "diamond_sword" }), num("n", "Amount (up to 32767)", 64, { min: 1, max: 32767 }), num("data", "Data value (0 normally)", 0, { min: 0 }),
    ], (v) => `give ${v.t} ${v.item} ${v.n} ${v.data}`),
  ], { title: "Items & Kits" });
}
"""
FILES['scripts/s_player.js'] = r"""// Terminal - Player category: gamemode, teleport, effects, enchanting, xp, health, inventory, spawn.
import {
  EFFECTS_ALL, EFFECTS_GOOD, EFFECTS_GOOD_OPT, EFFECTS_BAD, ENCHANTS, ENCH_MAX, LIST1, LIST2, LIST3, SETS, DIMENSIONS, DAMAGE_CAUSES,
} from "./data.js";
import {
  world, system, st, say, notify, exec, runPlain, effCmds, effTimed, resolvePlayers, qn, modeOf, getJSON, setJSON, heldItem, setHeld,
  heldSlot, mc, parseCoords, targetsOf, removeOneEffect, snapEffects, effectId, applyEffects,
} from "./lib.js";
import { M, P, C, T, A, tgt, ent, txt, num, sld, dd, tog, pick, pos } from "./forms.js";
import { startTimedMode, gmAlts as gmA } from "./sessions.js";
import { ghostMenu } from "./s_ghost.js";

const GM_NUM = { survival: 0, creative: 1, adventure: 2, default: 5, spectator: 6 };
const gmAlts = gmA;

// ---------- gamemode ----------
function timedGamemode(p, sel, mode, secs, retMode) {
  // timers live in sessions.js (real-time deadlines, saved in the world) so they can never be lost
  const players = resolvePlayers(p, sel);
  if (!players || !players.length) throw new Error("Pick a player from the list (not a custom selector) for timed modes.");
  for (const x of players) startTimedMode(x, mode, secs, retMode);
}

export function gamemodeMenu() {
  return M("§aGamemode Switcher", [
    P("Creative", () => [gmAlts("creative", "@s")]),
    P("Survival", () => [gmAlts("survival", "@s")]),
    P("Adventure", () => [gmAlts("adventure", "@s")]),
    P("Spectator", () => [gmAlts("spectator", "@s")]),
    P("Spectator 1 second, then back", (c) => timedGamemode(c.player, "@s", "spectator", 1)),
    P("Spectator 5 seconds, then back", (c) => timedGamemode(c.player, "@s", "spectator", 5)),
    P("Spectator 10 seconds, then back", (c) => timedGamemode(c.player, "@s", "spectator", 10)),
    P("Spectator 30 seconds, then back", (c) => timedGamemode(c.player, "@s", "spectator", 30)),
    P("Spectator 60 seconds, then back", (c) => timedGamemode(c.player, "@s", "spectator", 60)),
    P("Spectator 5 min, then back", (c) => timedGamemode(c.player, "@s", "spectator", 300)),
    T("Spectator for a custom time, then back", [
      num("secs", "Seconds in spectator", 15, { min: 1, max: 86400, req: true }),
      dd("ret", "Then switch back to", [["Whatever I was before", "previous"], "creative", "survival", "adventure"]),
    ], null, { run: (v, c) => { timedGamemode(c.player, "@s", "spectator", v.secs, v.ret); } }),
    T("Set gamemode (any player)", [
      tgt("t", "Player(s)"), dd("mode", "Gamemode", ["survival", "creative", "adventure", "spectator", "default"], 1),
    ], (v) => [gmAlts(v.mode, v.t)]),
    T("Timed gamemode (you choose how long)", [
      tgt("t", "Player(s)"), dd("mode", "Switch to", ["spectator", "creative", "survival", "adventure"]),
      num("secs", "Duration in seconds", 60, { min: 1, max: 86400, req: true }),
      dd("ret", "Then switch back to", [["Whatever they were before", "previous"], "creative", "survival", "adventure"]),
    ], null, { run: (v, c) => { timedGamemode(c.player, v.t, v.mode, v.secs, v.ret); } }),
  ], { title: "Gamemode" });
}

// ---------- teleport ----------
const snap = (p) => ({ x: p.location.x, y: p.location.y, z: p.location.z, d: p.dimension.id });
const sd = (id) => String(id).replace("minecraft:", "");

function safeTp(p, x, z) {
  try { p.teleport({ x: x + 0.5, y: 320, z: z + 0.5 }); } catch (e) { runPlain(p, `tp @s ${x} 320 ${z}`); }
  runPlain(p, "effect @s slow_falling 25 0 true");
  runPlain(p, "effect @s resistance 15 4 true");
  system.runTimeout(() => {
    try {
      const b = p.dimension.getTopmostBlock({ x: Math.floor(x), z: Math.floor(z) });
      if (b) p.teleport({ x: x + 0.5, y: b.location.y + 1, z: z + 0.5 });
    } catch (e) { /* ignore */ }
  }, 30);
}
export function goWP(p, w) {
  st.back = snap(p);
  try { p.teleport({ x: w.x, y: w.y, z: w.z }, { dimension: world.getDimension(w.d) }); } catch (e) {
    runPlain(p, `execute in ${sd(w.d)} run tp @s ${w.x} ${w.y} ${w.z}`);
  }
}

export function goHome(p) {
  const wps = getJSON("terminal:wps", {});
  const k = Object.keys(wps).find((n) => n.trim().toLowerCase() === "home");
  if (!k) { say(p, "§e[Terminal] No waypoint named \"home\" yet. Save one in Player > Teleport > Waypoints (name it home)."); return; }
  goWP(p, wps[k]);
  notify(p, "§a[Terminal] Teleported home");
}
function waypointsMenu() {
  return {
    type: "menu", label: "Waypoints (save / go / delete)", title: "Waypoints",
    body: "Saved in this world. Tap one to teleport there.",
    items: () => {
      const wps = getJSON("terminal:wps", {});
      const names = Object.keys(wps);
      const out = [
        T("Save my current position as...", [txt("name", "Waypoint name", "home", { req: true })], null, {
          run: (v, c) => {
            const w = getJSON("terminal:wps", {});
            const s = snap(c.player);
            w[v.name.slice(0, 24)] = { x: Math.round(s.x * 10) / 10, y: Math.round(s.y * 10) / 10, z: Math.round(s.z * 10) / 10, d: s.d };
            setJSON("terminal:wps", w);
            notify(c.player, `§a[OK] §fsaved waypoint "${v.name}"`);
          },
        }),
      ];
      for (const n of names) {
        const w = wps[n];
        out.push(P(`Go: ${n}  (${Math.round(w.x)}, ${Math.round(w.y)}, ${Math.round(w.z)} ${sd(w.d)})`, (c) => { goWP(c.player, w); notify(c.player, `§a[OK] §fteleported to ${n}`); }));
      }
      if (names.length) {
        out.push(T("Delete a waypoint", [dd("name", "Waypoint", names)], null, {
          run: (v, c) => { const w = getJSON("terminal:wps", {}); delete w[v.name]; setJSON("terminal:wps", w); notify(c.player, `§e[OK] deleted ${v.name}`); },
        }));
        out.push(P("§cDelete ALL waypoints", (c) => { setJSON("terminal:wps", {}); notify(c.player, "§e[OK] all waypoints deleted"); }, { confirm: "Delete every saved waypoint?" }));
      }
      return out;
    },
  };
}

export function teleportMenu() {
  return M("§eTeleportation", [
    P("To world spawn", (c) => {
      st.back = snap(c.player);
      const s = world.getDefaultSpawnLocation();
      safeTp(c.player, Math.floor(s.x), Math.floor(s.z));
      notify(c.player, "§a[OK] §fgoing to world spawn");
    }),
    P("To 0, 0 (safe landing on the surface)", (c) => { st.back = snap(c.player); safeTp(c.player, 0, 0); notify(c.player, "§a[OK] §fgoing to 0, 0"); }),
    P("To the surface above me", (c) => {
      const p = c.player;
      st.back = snap(p);
      try {
        const b = p.dimension.getTopmostBlock({ x: Math.floor(p.location.x), z: Math.floor(p.location.z) });
        if (b) { p.teleport({ x: p.location.x, y: b.location.y + 1, z: p.location.z }); notify(p, "§a[OK] §fsurface"); return; }
      } catch (e) { /* ignore */ }
      return "tp @s ~ 320 ~";
    }),
    P("Back to where I was before my last terminal teleport", (c) => {
      if (!st.back) { notify(c.player, "§e[Terminal] No saved location yet."); return; }
      const b = st.back; st.back = snap(c.player);
      try { c.player.teleport({ x: b.x, y: b.y, z: b.z }, { dimension: world.getDimension(b.d) }); } catch (e) { return `tp @s ${b.x} ${b.y} ${b.z}`; }
    }),
    C("Up 10", "tp @s ~ ~10 ~"), C("Up 50", "tp @s ~ ~50 ~"), C("Up 100", "tp @s ~ ~100 ~"), C("Down 10", "tp @s ~ ~-10 ~"),
    P("To the Nether at matching coordinates (x/8, z/8)", (c) => {
      st.back = snap(c.player);
      const l = c.player.location;
      return `execute in nether run tp @s ${Math.floor(l.x / 8)} 100 ${Math.floor(l.z / 8)}`;
    }),
    P("To the Overworld at matching coordinates (x*8, z*8)", (c) => {
      st.back = snap(c.player);
      const l = c.player.location;
      return `execute in overworld run tp @s ${Math.floor(l.x * 8)} 100 ${Math.floor(l.z * 8)}`;
    }),
    waypointsMenu(),
    T("Teleport (every option)", [
      ent("who", "Who to teleport"),
      dd("mode", "Destination type", [["To coordinates", "coord"], ["To a player / entity", "entity"]]),
      dd("dim", "Dimension", DIMENSIONS),
      pos("pos", "Coordinates", "0 100 0", { req: false }),
      tgt("dest", "...or destination player"),
      txt("yaw", "Rotation: yaw (optional, left/right)", "", { ph: "0-360" }),
      txt("pitch", "Rotation: pitch (optional, up/down)", "", { ph: "-90 to 90" }),
      pos("face", "Face toward (optional)", "", { req: false }),
      tog("check", "Check for blocks (do not teleport into walls)", false),
    ], (v, c) => {
      st.back = snap(c.player);
      let body;
      if (v.mode === "coord") {
        if (!parseCoords(v.pos)) throw new Error("Coordinates need 3 values, e.g. 0 100 0 or ~ ~10 ~");
        body = `tp ${v.who} ${v.pos}`;
        if (v.face) body += ` facing ${v.face}`;
        else if (v.yaw !== "" || v.pitch !== "") body += ` ${v.yaw === "" ? "~" : v.yaw} ${v.pitch === "" ? "~" : v.pitch}`;
        if (v.check) body += " true";
      } else body = `tp ${v.who} ${v.dest}`;
      return v.dim ? `execute in ${v.dim} run ${body}` : body;
    }),
    T("Move relative to me", [
      ent("who", "Who"), num("dx", "East (+) / West (-)", 0, { float: true }), num("dy", "Up (+) / Down (-)", 10, { float: true }),
      num("dz", "South (+) / North (-)", 0, { float: true }),
    ], (v) => `tp ${v.who} ~${v.dx} ~${v.dy} ~${v.dz}`),
    T("Spread players out randomly", [
      pos("c", "Center (x z only: use two values like: 0 0)", "0 0", { kind: "xz" }),
      num("dist", "Minimum distance between players", 20, { min: 0 }), num("range", "Maximum distance from center", 200, { min: 1 }),
      tgt("who", "Who", { def: 1 }),
    ], (v) => {
      const t = v.c.trim().split(/\s+/);
      if (t.length !== 2) throw new Error("Center needs exactly two values: x z");
      return `spreadplayers ${t[0]} ${t[1]} ${v.dist} ${v.range} ${v.who}`;
    }),
  ], { title: "Teleportation" });
}

// ---------- effects ----------
const allGood = (sel) => EFFECTS_GOOD.map((e) => effCmds(sel, e, 255));
const optGood = (p, sel) => exec(p, EFFECTS_GOOD_OPT.map((e) => effCmds(sel, e, 255)), { opt: true, quiet: true, noRemember: true });
const secs = (s) => s * 60; // minutes -> seconds

export function effectsMenu() {
  const fun = [
    ["Gravity Defiance (float 10s then glide)", () => ["effect @s levitation 10 5 true", "effect @s slow_falling 45 0 true"]],
    ["Moon Walker (huge jump + slow fall, 10 min)", () => [effTimed("@s", "jump_boost", secs(10), 12), effTimed("@s", "slow_falling", secs(10), 0)]],
    ["Ghost (invisible + night vision + fast, 10 min)", () => [effTimed("@s", "invisibility", secs(10), 0), effTimed("@s", "night_vision", secs(10), 0), effTimed("@s", "speed", secs(10), 4)]],
    ["Hulk (strength 255, resistance 255, health boost 255, jump 6, 10 min)", () => [effTimed("@s", "strength", secs(10), 255), effTimed("@s", "resistance", secs(10), 255), effTimed("@s", "jump_boost", secs(10), 6), effTimed("@s", "health_boost", secs(10), 255)]],
    ["Speed Demon (speed 10 + haste 10, 10 min)", () => [effTimed("@s", "speed", secs(10), 10), effTimed("@s", "haste", secs(10), 10)]],
    ["Aquaman (conduit + water breathing + night vision, 20 min)", () => [effTimed("@s", "conduit_power", secs(20), 0), effTimed("@s", "water_breathing", secs(20), 0), effTimed("@s", "night_vision", secs(20), 0), effTimed("@s", "speed", secs(20), 2)]],
    ["Immortal (60s: resistance, regen, absorption, health boost 255)", () => [effTimed("@s", "resistance", 60, 255), effTimed("@s", "regeneration", 60, 255), effTimed("@s", "absorption", 60, 255), effTimed("@s", "health_boost", 60, 255), effTimed("@s", "fire_resistance", 60, 0)]],
    ["Rocket (launch up 3s then glide down)", () => ["effect @s levitation 3 60 true", "effect @s slow_falling 40 0 true"]],
    ["Disco (all-bad-but-harmless 20s: nausea+darkness+speed)", () => ["effect @s nausea 20 5 true", "effect @s darkness 20 0 true", "effect @s speed 20 5 true"]],
    ["Giant Health (health boost 255 + absorption 255, 10 min)", () => [effTimed("@s", "health_boost", secs(10), 255), effTimed("@s", "absorption", secs(10), 255), effTimed("@s", "instant_health", 1, 255)]],
    ["Tank (resistance, absorption, health boost, regen, strength all 255, 10 min)", () => [effTimed("@s", "resistance", secs(10), 255), effTimed("@s", "absorption", secs(10), 255), effTimed("@s", "health_boost", secs(10), 255), effTimed("@s", "regeneration", secs(10), 255), effTimed("@s", "strength", secs(10), 255)]],
    ["Night Vision (infinite)", () => [effCmds("@s", "night_vision", 0)]],
    ["Invisibility (infinite)", () => [effCmds("@s", "invisibility", 0)]],
  ];
  return M("§dUltimate Effects Suite", [
    P("§dALL good effects: level 255, infinite, no particles", (c) => { optGood(c.player, "@s"); return allGood("@s"); }),
    P("ALL good + invisibility + sensible Speed/Jump (infinite)", (c) => {
      optGood(c.player, "@s");
      return [...allGood("@s"), effCmds("@s", "invisibility", 0), effCmds("@s", "speed", 8), effCmds("@s", "jump_boost", 6)];
    }),
    P("Max usable Speed & Jump only (speed 8, jump 6, infinite)", () => [effCmds("@s", "speed", 8), effCmds("@s", "jump_boost", 6)]),
    P("Survival boost (level II: speed, haste, resist, strength, regen)", () => ["speed", "haste", "resistance", "strength", "regeneration"].map((e) => effCmds("@s", e, 1))),
    P("Full heal + feed", () => ["effect @s instant_health 1 255 true", "effect @s saturation 5 255 true"]),
    C("Clear ALL effects on me", "effect @s clear"),
    T("Remove ONE effect, keep the rest (e.g. clear invisibility)", [pick("eff", "Effect to remove", EFFECTS_ALL, 0)], null, {
      run: (v, c) => {
        const r = removeOneEffect(c.player, v.eff);
        if (r === "absent") notify(c.player, "§e[Terminal] You do not have " + v.eff + ".");
        else if (r === "fallback") notify(c.player, "§a[OK] §fremoved " + v.eff + " (this game version cannot list effects, so others were left alone)");
        else if (r) notify(c.player, "§a[OK] §fremoved " + v.eff + ", everything else kept");
        else throw new Error("could not remove " + v.eff);
      },
    }),
    T("Clear ALL my effects EXCEPT one", [pick("eff", "Effect to keep", EFFECTS_ALL, 0)], null, {
      run: (v, c) => {
        const snap = snapEffects(c.player);
        if (!snap) throw new Error("This game version cannot list your effects, so it cannot tell which one to keep.");
        const keep = snap.filter((e) => e.id === v.eff);
        exec(c.player, "effect @s clear", { quiet: true, noRemember: true });
        applyEffects(c.player, keep);
        notify(c.player, keep.length ? "§a[OK] §fkept only " + v.eff : "§e[Terminal] You did not have " + v.eff + "; all effects cleared.");
      },
    }),
    M("§cCurse another player (bad effects)", [
      T("Every negative effect on a target", [
        ent("t", "Target", { def: 2 }), dd("mode", "Strength", [["MAX: level 255, infinite, no particles", "max"], ["Regular: level 2, 60 seconds", "reg"]]),
        tog("hide", "Hide particles", true),
      ], (v) => EFFECTS_BAD.map((e) => (v.mode === "max" ? effCmds(v.t, e, 255, v.hide) : effTimed(v.t, e, 60, 1, v.hide))), {
        confirm: (v) => `This applies EVERY negative effect (${EFFECTS_BAD.length}) to ${v.t} ${v.mode === "max" ? "at level 255 forever. That includes instant damage and fatal poison and can kill them." : "for 60 seconds."}`,
      }),
      P("Max curse on everyone EXCEPT me", (c) => EFFECTS_BAD.map((e) => effCmds('@a[name=!' + qn(c.player.name) + ']', e, 255)), { confirm: "Apply every negative effect at level 255 (infinite, no particles) to EVERY other player?" }),
      P("Regular curse on everyone except me (60s)", (c) => EFFECTS_BAD.map((e) => effTimed('@a[name=!' + qn(c.player.name) + ']', e, 60, 1))),
      P("Remove all effects from everyone except me", (c) => "effect @a[name=!" + qn(c.player.name) + "] clear"),
    ], { title: "Curse a player" }),
    M("§bFun presets", fun.map(([l, f]) => P(l, () => f())), { title: "Fun effect presets" }),
    T("Custom effect (every option)", [
      ent("t", "Target"), pick("eff", "Effect", EFFECTS_ALL, 0),
      tog("inf", "Infinite duration", false), num("secs", "Duration in seconds (ignored if infinite)", 60, { min: 1, max: 1000000 }),
      num("amp", "Amplifier / level (0 = level I, 255 = max)", 0, { min: 0, max: 255 }), tog("hide", "Hide particles", true),
    ], (v) => [v.inf ? effCmds(v.t, v.eff, v.amp, v.hide) : effTimed(v.t, v.eff, v.secs, v.amp, v.hide)]),
    T("Clear effects (everything or one)", [ent("t", "Target"), pick("eff", "Which", [["ALL effects", "*"], ...EFFECTS_ALL])], (v) => (v.eff === "*" ? `effect ${v.t} clear` : `effect ${v.t} ${v.eff} 0`)),
  ], { title: "Effects" });
}

// ---------- enchanting ----------
export const TAG = { main: "term_ench_main", alt: "term_ench_alt", bane: "term_ench_bane" };
// keep the scoreboards used by /function enchant_all in step with the tags
export function syncBoards(p) {
  for (const o of ["enchant_toggle", "enchant_alt_toggle"]) runPlain(p, "scoreboard objectives add " + o + " dummy");
  runPlain(p, "scoreboard players set @s enchant_toggle " + (p.hasTag(TAG.main) ? 1 : 0));
  runPlain(p, "scoreboard players set @s enchant_alt_toggle " + (p.hasTag(TAG.alt) ? 1 : 0));
}
const ec = (list) => list.map(([id, lvl]) => `enchant @s ${id} ${lvl}`);
// The three auto-enchant orders. Whichever list goes first wins any conflict
// (e.g. Sharpness blocks Smite and Bane of Arthropods), so each order favours a different weapon.
//   main: List 1 > 2 > 3 (sharpness)   alt: List 2 > 1 > 3 (smite)   bane: List 3 > 1 > 2 (bane of arthropods)
export const ORDERS = { main: [LIST1, LIST2, LIST3], alt: [LIST2, LIST1, LIST3], bane: [LIST3, LIST1, LIST2] };
const ORDER_NAME = { main: "Main chain (1 > 2 > 3)", alt: "Alt set (2 > 1 > 3)", bane: "Bane set (3 > 1 > 2)" };
export const enchState = (p) => ["main", "alt", "bane"].find((k) => p.hasTag(TAG[k])) || null;
export function setEnchMode(p, mode) {
  for (const k of Object.keys(TAG)) { if (k !== mode && p.hasTag(TAG[k])) p.removeTag(TAG[k]); }
  if (mode && !p.hasTag(TAG[mode])) p.addTag(TAG[mode]);
  syncBoards(p);
}
const toggleEnch = (p, key) => {
  const on = enchState(p) !== key;
  setEnchMode(p, on ? key : null);
  notify(p, on ? "§a[Terminal] Auto-enchant: " + ORDER_NAME[key] : "§c[Terminal] Auto-enchant OFF");
};
export function activeEnchantLists(p) {
  const k = enchState(p);
  return k ? ORDERS[k] : [];
}
export const nodeEnch = (key) => {
  const lab = { main: "§2Auto-enchant: Main chain (1 > 2 > 3)", alt: "§6Auto-enchant: Alt set (2 > 1 > 3)", bane: "§eAuto-enchant: Bane set (3 > 1 > 2)" }[key];
  return P((p) => `${lab}  [${enchState(targetsOf(p)[0] || p) === key ? "§aON" : "§foff"}]`, (c) => { toggleEnch(c.player, key); }, { stay: true, noRemember: true, key: "ench_" + key });
};
const ALL_ENCH_ORDER = () => [...LIST3, ...LIST2, ...LIST1, ...ENCHANTS.filter(([id]) => !["binding", "vanishing"].includes(id)).filter(([id]) => ![...LIST1, ...LIST2, ...LIST3].some(([x]) => x === id))];

const subj = (p) => { const t = targetsOf(p); return t[0] || p; };
export function enchantMenu() {
  const state = (p, k) => (enchState(p) === k ? "§aON" : "§foff");
  const sets = Object.keys(SETS).map((k) => P("Held item: " + k.replace(/_/g, " "), () => ec(SETS[k]), { opt: true }));
  return M("§bAuto-Enchanter & Enchants", [
    P((p) => `§2Auto-enchant: Main chain, lists 1 > 2 > 3  [${state(subj(p), "main")}§2]`, (c) => { toggleEnch(c.player, "main"); }, { stay: true, noRemember: true, key: "ench_main" }),
    P((p) => `§6Auto-enchant: Alt set, lists 2 > 1 > 3  [${state(subj(p), "alt")}§6]`, (c) => { toggleEnch(c.player, "alt"); }, { stay: true, noRemember: true, key: "ench_alt" }),
    P((p) => `§eAuto-enchant: Bane set, lists 3 > 1 > 2  [${state(subj(p), "bane")}§e]`, (c) => { toggleEnch(c.player, "bane"); }, { stay: true, noRemember: true, key: "ench_bane" }),
    P("Enchant held item NOW: Main chain (1 > 2 > 3)", () => [...ec(LIST1), ...ec(LIST2), ...ec(LIST3)], { opt: true }),
    P("Enchant held item NOW: Alt set (2 > 1 > 3)", () => [...ec(LIST2), ...ec(LIST1), ...ec(LIST3)], { opt: true }),
    P("Enchant held item NOW: Bane set (3 > 1 > 2)", () => [...ec(LIST3), ...ec(LIST1), ...ec(LIST2)], { opt: true }),
    P("Enchant held item NOW: List 1 only", () => ec(LIST1), { opt: true }),
    C("/function enchant_all  (the original 29-enchant list on the nearest player)", "function enchant_all", { noTarget: true, feedback: true }),
    P("Enchant held item of EVERY player with a toggle on", (c) => {
      let n = 0;
      for (const pl of world.getPlayers()) {
        const ls = activeEnchantLists(pl);
        if (!ls.length || !heldItem(pl)) continue;
        for (const l of ls) for (const [id, lvl] of l) runPlain(pl, `enchant @s ${id} ${lvl}`);
        n++;
      }
      notify(c.player, `§a[OK] §fenchanted the held item of ${n} player(s) with a toggle on`);
    }, { noTarget: true, noRemember: true }),
    P("Enchant held item NOW: List 3 only", () => ec(LIST3), { opt: true }),
    P("Enchant held item NOW: EVERY enchant at max (alt first)", () => ec(ALL_ENCH_ORDER()), { opt: true }),
    M("Best set for a specific item (held)", sets, { title: "Quick sets" }),
    T("Custom enchant (every option)", [
      tgt("t", "Player whose held item is enchanted"), pick("ench", "Enchantment", ENCHANTS.map(([id, m]) => [`${id} (max ${m})`, id])),
      tog("max", "Use the maximum level", true), num("lvl", "Level (used when 'maximum' is off)", 1, { min: 1, max: 255 }),
    ], (v) => {
      const id = v.ench;
      const lvl = v.max ? (ENCH_MAX[id] || 1) : v.lvl;
      return `enchant ${v.t} ${id} ${lvl}`;
    }),
    M("Individual max-level enchants (held item)", ENCHANTS.map(([id, m]) => C(`${id} ${m}`, `enchant @s ${id} ${m}`)), { title: "Individual enchants" }),
  ], { title: "Enchanter", body: "The auto-enchanter re-enchants whatever you hold, whenever you switch items, using your lists. Conflicts fail harmlessly." });
}

// ---------- xp ----------
export function xpMenu() {
  return M("§3XP & Levels", [
    C("+10 levels", "xp 10L @s"), C("+100 levels", "xp 100L @s"), C("+1,000 levels", "xp 1000L @s"), C("+10,000 levels", "xp 10000L @s"),
    C("+1,000 XP points", "xp 1000 @s"), C("+100,000 XP points", "xp 100000 @s"),
    P("Reset my XP to 0", () => ["xp -2147483647L @s"], { confirm: "Remove all your XP levels?" }),
    P("+1,000 levels for everyone", () => "xp 1000L @a"),
    T("XP (every option)", [
      tgt("t", "Player(s)"), num("amt", "Amount (negative removes)", 50, { min: -2147483647, max: 2147483647 }),
      dd("unit", "Unit", [["Levels", "L"], ["XP points", ""]]),
    ], (v) => `xp ${v.amt}${v.unit} ${v.t}`),
  ], { title: "XP" });
}

// ---------- health ----------
export function healthMenu() {
  return M("§cHealth, Food & Damage", [
    P("Full heal + feed", () => ["effect @s instant_health 1 255 true", "effect @s saturation 5 255 true"]),
    P("God mode 10 min (resistance + regen + absorption + health boost + fire)", () => [effTimed("@s", "resistance", 600, 255), effTimed("@s", "regeneration", 600, 255), effTimed("@s", "absorption", 600, 255), effTimed("@s", "health_boost", 600, 255), effTimed("@s", "fire_resistance", 600, 0)]),
    C("Extinguish fire", "effect @s fire_resistance 2 0 true"),
    P("§cKill myself", () => "kill @s", { confirm: "Kill yourself?" }),
    T("Damage something", [
      ent("t", "Target"), num("amt", "Damage amount (half-hearts)", 4, { min: 0, max: 2147483647 }),
      pick("cause", "Damage cause", DAMAGE_CAUSES, 0), txt("by", "Damaged by this entity (selector, optional)", "", { ph: "@e[type=zombie,c=1]" }),
    ], (v) => `damage ${v.t} ${v.amt} ${v.cause}${v.by ? " entity " + v.by : ""}`),
    T("Heal / feed (choose)", [
      ent("t", "Target"), tog("heal", "Heal fully", true), tog("feed", "Feed fully", true), tog("clr", "Clear bad effects (clears ALL effects)", false),
    ], (v) => [v.heal ? `effect ${v.t} instant_health 1 255 true` : null, v.feed ? `effect ${v.t} saturation 5 255 true` : null, v.clr ? `effect ${v.t} clear` : null]),
  ], { title: "Health" });
}

// ---------- inventory ----------
function withHeld(p, fn, what) {
  const it = heldItem(p);
  if (!it) { notify(p, "§e[Terminal] Hold an item first (" + what + ")."); return; }
  fn(it);
}
export function inventoryMenu() {
  return M("§bInventory & Held Item", [
    P("Repair held item fully", (c) => withHeld(c.player, (it) => {
      const d = it.getComponent("minecraft:durability");
      if (!d) { notify(c.player, "§e[Terminal] That item has no durability."); return; }
      d.damage = 0; setHeld(c.player, it); notify(c.player, "§a[OK] §frepaired");
    }, "repair")),
    P("Repair EVERYTHING in my inventory", (c) => {
      try {
        const cont = c.player.getComponent("minecraft:inventory").container;
        let n = 0;
        for (let i = 0; i < cont.size; i++) {
          const it = cont.getItem(i);
          const d = it && it.getComponent("minecraft:durability");
          if (d && d.damage > 0) { d.damage = 0; cont.setItem(i, it); n++; }
        }
        notify(c.player, `§a[OK] §frepaired ${n} items`);
      } catch (e) { notify(c.player, "§c[Terminal] Could not repair: " + (e.message || e)); }
    }),
    T("Rename held item", [txt("name", "New name (color codes with the section sign work)", "", { req: true })], null, {
      run: (v, c) => withHeld(c.player, (it) => { it.nameTag = v.name; setHeld(c.player, it); notify(c.player, "§a[OK] §frenamed"); }, "rename"),
    }),
    T("Set held stack size", [num("n", "Amount", 64, { min: 1, max: 255 })], null, {
      run: (v, c) => withHeld(c.player, (it) => { it.amount = Math.min(v.n, it.maxAmount); setHeld(c.player, it); notify(c.player, "§a[OK] §fstack = " + it.amount); }, "stack"),
    }),
    T("Duplicate held item", [num("n", "Copies (stacks)", 1, { min: 1, max: 36 })], null, {
      run: (v, c) => withHeld(c.player, (it) => {
        const cont = c.player.getComponent("minecraft:inventory").container;
        let n = 0;
        for (let i = 0; i < v.n; i++) { if (cont.addItem(it.clone())) break; n++; }
        notify(c.player, `§a[OK] §fduplicated x${n}`);
      }, "duplicate"),
    }),
    P("Clear my inventory", () => "clear @s", { confirm: "Delete everything in your inventory?" }),
    P("Clear my armor", () => ["head", "chest", "legs", "feet"].map((s) => `replaceitem entity @s slot.armor.${s} 0 air`)),
    P("Clear my hotbar", () => Array.from({ length: 9 }, (_, i) => `replaceitem entity @s slot.hotbar ${i} air`), { confirm: "Delete your hotbar?" }),
    P("Clear EVERYONE'S inventory", () => "clear @a", { confirm: "Delete EVERY player's inventory?" }),
    T("Clear (every option)", [
      tgt("t", "Player(s)"), txt("item", "Item id (empty = everything)", "", { ph: "diamond" }),
      num("data", "Data value (-1 = any)", -1, { min: -1 }), num("max", "Max amount to remove (empty = all)", "", { min: 0 }),
    ], (v) => `clear ${v.t}${v.item ? " " + v.item + " " + v.data + (v.max !== "" ? " " + v.max : "") : ""}`),
    T("Replace an inventory slot", [
      ent("t", "Target"),
      dd("slot", "Slot type", ["slot.hotbar", "slot.inventory", "slot.armor.head", "slot.armor.chest", "slot.armor.legs", "slot.armor.feet", "slot.weapon.mainhand", "slot.weapon.offhand", "slot.enderchest", "slot.saddle", "slot.armor", "slot.chest", "slot.equippable"]),
      num("id", "Slot number", 0, { min: 0, max: 53 }), dd("mode", "If the slot is occupied", [["Replace it", "replace"], ["Keep it", "keep"]]),
      txt("item", "Item id (air = empty the slot)", "diamond_sword", { req: true }), num("n", "Amount", 1, { min: 1, max: 255 }), num("data", "Data value", 0, { min: 0 }),
    ], (v) => `replaceitem entity ${v.t} ${v.slot} ${v.id} ${v.mode} ${v.item} ${v.n} ${v.data}`),
    T("Give with lock / keep-on-death", [
      tgt("t", "Player(s)"), txt("item", "Item id", "diamond_sword", { req: true }), num("n", "Amount", 1, { min: 1, max: 32767 }),
      dd("lock", "Item lock", [["None", ""], ["Locked in slot", "lock_in_slot"], ["Locked in inventory", "lock_in_inventory"]]),
      tog("keep", "Keep on death", false), txt("place", "Can place on (block ids, comma separated)", "", { ph: "stone,dirt" }), txt("destroy", "Can destroy (block ids, comma separated)", "", { ph: "stone" }),
    ], (v) => {
      const comp = {};
      if (v.lock) comp.item_lock = { mode: v.lock };
      if (v.keep) comp.keep_on_death = {};
      const list = (s) => s.split(",").map((x) => x.trim()).filter(Boolean);
      if (v.place) comp.can_place_on = { blocks: list(v.place) };
      if (v.destroy) comp.can_destroy = { blocks: list(v.destroy) };
      const json = Object.keys(comp).length ? " " + JSON.stringify(comp) : "";
      return `give ${v.t} ${v.item} ${v.n} 0${json}`;
    }),
  ], { title: "Inventory" });
}

// ---------- spawn ----------
export function spawnMenu() {
  return M("§aSpawn Points", [
    C("Set MY spawn here", "spawnpoint @s ~ ~ ~"), C("Set WORLD spawn here", "setworldspawn ~ ~ ~"), C("Clear my spawn point", "clearspawnpoint @s"),
    T("Set player spawn point", [tgt("t", "Player(s)"), pos("pos", "Position")], (v) => `spawnpoint ${v.t} ${v.pos}`),
    T("Set world spawn", [pos("pos", "Position")], (v) => `setworldspawn ${v.pos}`),
    T("Clear spawn point", [tgt("t", "Player(s)")], (v) => `clearspawnpoint ${v.t}`),
  ], { title: "Spawn" });
}
"""
FILES['scripts/s_world.js'] = r"""// Terminal - World category: time, weather, difficulty, gamerules, locate, ticking areas, structures, fog, camera, events, soft border.
import { GAMERULES, GR_TYPE, BIOMES, STRUCTURES, FOG_IDS, MOB_EVENTS, L } from "./data.js";
import { st, notify, say, setJSON, getJSON, exec } from "./lib.js";
import { M, P, C, T, A, tgt, ent, txt, num, sld, dd, tog, pick, pos } from "./forms.js";

export function timeMenu() {
  const names = ["sunrise", "day", "noon", "sunset", "night", "midnight"];
  return M("§6Time", [
    ...names.map((n) => C("Set " + n, `time set ${n}`)),
    C("Freeze time (stop day/night cycle)", "gamerule dodaylightcycle false"), C("Unfreeze time", "gamerule dodaylightcycle true"),
    C("Always day ON", "alwaysday true"), C("Always day OFF", "alwaysday false"),
    C("Show current time", "time query daytime", { feedback: true }),
    C("Show world age / day count", ["time query gametime", "time query day"], { feedback: true }),
    T("Set time (every option)", [
      dd("name", "Named time", [["(use ticks below)", ""], ...names]), num("ticks", "Ticks (0-24000; 0 = sunrise, 6000 = noon, 12000 = sunset, 18000 = midnight)", 6000, { min: 0 }),
    ], (v) => `time set ${v.name || v.ticks}`),
    T("Add time", [num("ticks", "Ticks to add (negative not allowed)", 1000, { min: 0 })], (v) => `time add ${v.ticks}`),
    T("Query time", [dd("q", "What", [["Time of day", "daytime"], ["World age", "gametime"], ["Day count", "day"]])], (v) => `time query ${v.q}`, { feedback: true }),
    T("Day lock / always day", [tog("on", "Lock the time to day", true)], (v) => `alwaysday ${v.on}`),
  ], { title: "Time" });
}

export function weatherMenu() {
  return M("§9Weather", [
    C("Clear", "weather clear"), C("Rain", "weather rain"), C("Thunderstorm", "weather thunder"),
    C("Clear for a very long time", "weather clear 1000000"), C("Storm for a very long time", "weather thunder 1000000"),
    C("Toggle rain/clear", "toggledownfall"),
    C("Lock weather (stop weather changes)", ["weather clear 1000000", "gamerule doweathercycle false"]), C("Unlock weather", "gamerule doweathercycle true"),
    T("Weather (every option)", [
      dd("type", "Type", ["clear", "rain", "thunder"]), num("dur", "Duration in ticks (20 = 1 second, empty = random)", "", { min: 1, max: 1000000000 }),
    ], (v) => `weather ${v.type}${v.dur !== "" ? " " + v.dur : ""}`),
  ], { title: "Weather" });
}

export function difficultyMenu() {
  return M("§cDifficulty", ["peaceful", "easy", "normal", "hard"].map((d) => C(d[0].toUpperCase() + d.slice(1), `difficulty ${d}`)), { title: "Difficulty" });
}

const GR_PRESETS = [
  ["Keep inventory ON", ["gamerule keepinventory true"]], ["Keep inventory OFF", ["gamerule keepinventory false"]],
  ["Mob griefing OFF (creepers/endermen cannot break blocks)", ["gamerule mobgriefing false"]], ["Mob griefing ON", ["gamerule mobgriefing true"]],
  ["No mob spawning", ["gamerule domobspawning false"]], ["Mob spawning ON", ["gamerule domobspawning true"]],
  ["Daylight cycle OFF", ["gamerule dodaylightcycle false"]], ["Daylight cycle ON", ["gamerule dodaylightcycle true"]],
  ["Weather cycle OFF", ["gamerule doweathercycle false"]], ["Weather cycle ON", ["gamerule doweathercycle true"]],
  ["Fire spread OFF", ["gamerule dofiretick false"]], ["Fire spread ON", ["gamerule dofiretick true"]],
  ["TNT explosions OFF", ["gamerule tntexplodes false"]], ["TNT explosions ON", ["gamerule tntexplodes true"]],
  ["Show coordinates ON", ["gamerule showcoordinates true"]], ["Show coordinates OFF", ["gamerule showcoordinates false"]],
  ["Instant respawn ON", ["gamerule doimmediaterespawn true"]], ["Natural regeneration OFF (hardcore feel)", ["gamerule naturalregeneration false"]],
  ["Natural regeneration ON", ["gamerule naturalregeneration true"]], ["PvP OFF", ["gamerule pvp false"]], ["PvP ON", ["gamerule pvp true"]],
  ["Fall damage OFF", ["gamerule falldamage false"]], ["Fall damage ON", ["gamerule falldamage true"]],
  ["Drowning damage OFF", ["gamerule drowningdamage false"]], ["Fire damage OFF", ["gamerule firedamage false"]], ["Freeze damage OFF", ["gamerule freezedamage false"]],
  ["Phantoms (insomnia) OFF", ["gamerule doinsomnia false"]], ["Sleeping needs only 1 player (0%)", ["gamerule playerssleepingpercentage 0"]],
  ["Random tick speed 3 (default)", ["gamerule randomtickspeed 3"]], ["Random tick speed 20 (fast crops)", ["gamerule randomtickspeed 20"]],
  ["Random tick speed 100 (very fast)", ["gamerule randomtickspeed 100"]], ["Random tick speed 1000 (insane)", ["gamerule randomtickspeed 1000"]],
  ["Drops: entity/mob/tile loot all ON", ["gamerule doentitydrops true", "gamerule domobloot true", "gamerule dotiledrops true"]],
  ["Command blocks ON", ["gamerule commandblocksenabled true"]], ["Command blocks OFF", ["gamerule commandblocksenabled false"]],
  ["Unlock all recipes on join ON", ["gamerule recipesunlock true"]], ["Show death messages ON", ["gamerule showdeathmessages true"]],
];

export function gamerulesMenu() {
  return M("§5Gamerules", [
    P("§dPeaceful creative sandbox (everything safe)", () => [
      "gamerule keepinventory true", "gamerule mobgriefing false", "gamerule domobspawning false", "gamerule doweathercycle false",
      "gamerule dodaylightcycle false", "gamerule doinsomnia false", "gamerule dofiretick false", "gamerule tntexplodes false",
      "gamerule showcoordinates true", "gamerule doimmediaterespawn true", "difficulty peaceful", "time set day", "weather clear",
    ], { confirm: "Applies about a dozen safe-sandbox rules: keep inventory, no mob griefing/spawning, no weather, frozen daytime, coordinates on, peaceful, etc." }),
    P("§cVanilla defaults (reset the common rules)", () => [
      "gamerule keepinventory false", "gamerule mobgriefing true", "gamerule domobspawning true", "gamerule doweathercycle true",
      "gamerule dodaylightcycle true", "gamerule doinsomnia true", "gamerule dofiretick true", "gamerule tntexplodes true",
      "gamerule showcoordinates false", "gamerule doimmediaterespawn false", "gamerule naturalregeneration true", "gamerule pvp true",
      "gamerule falldamage true", "gamerule drowningdamage true", "gamerule firedamage true", "gamerule freezedamage true",
      "gamerule randomtickspeed 3", "gamerule playerssleepingpercentage 100", "gamerule spawnradius 10",
    ], { confirm: "Reset the common gamerules to their vanilla defaults?" }),
    M("Quick toggles", GR_PRESETS.map(([l, c]) => C(l, c)), { title: "Quick gamerules" }),
    T("Set ANY gamerule", [
      pick("rule", "Gamerule", GAMERULES.map(([n, t]) => [`${n}  (${t === "bool" ? "true/false" : "number"})`, n])),
      tog("b", "Value for true/false rules", true), num("n", "Value for number rules", 3, { min: 0, max: 2147483647 }),
    ], (v) => `gamerule ${v.rule} ${GR_TYPE[v.rule] === "int" ? v.n : (GR_TYPE[v.rule] === undefined ? (v.b) : v.b)}`),
    T("Look up a gamerule's current value", [pick("rule", "Gamerule", GAMERULES.map(([n]) => n))], (v) => `gamerule ${v.rule}`, { feedback: true }),
    C("Show ALL gamerule values", GAMERULES.map(([n]) => `gamerule ${n}`), { feedback: true }),
  ], { title: "Gamerules" });
}

export function locateMenu() {
  const top = ["village", "stronghold", "ancient_city", "mansion", "monument", "fortress", "bastion_remnant", "end_city", "trial_chambers", "pillager_outpost", "shipwreck", "mineshaft", "buried_treasure", "trail_ruins", "ruined_portal"];
  const loc = (s) => [`locate structure ${s}`, `locate structure ${s.replace(/_/g, "")}`];
  return M("§bLocate", [
    ...top.map((s) => C("Nearest " + s.replace(/_/g, " "), [loc(s)], { feedback: true })),
    T("Locate (every option)", [
      dd("kind", "What", [["Structure", "structure"], ["Biome", "biome"]]), pick("s", "Structure", STRUCTURES), pick("b", "Biome", BIOMES),
    ], (v) => (v.kind === "structure" ? [loc(v.s)] : `locate biome ${v.b}`), { feedback: true }),
  ], { title: "Locate" });
}

export function tickingMenu() {
  return M("§eTicking Areas", [
    C("Add ticking area here (radius 4)", "tickingarea add circle ~ ~ ~ 4 term_here", {}),
    C("List all ticking areas", "tickingarea list all-dimensions", { feedback: true }),
    P("§cRemove ALL ticking areas", () => "tickingarea remove_all", { confirm: "Remove every ticking area?" }),
    T("Add / remove (every option)", [
      dd("act", "Action", [["Add circle", "circle"], ["Add box", "box"], ["Remove by name", "remove"], ["Preload on/off", "preload"], ["Remove all", "remove_all"], ["List", "list"]]),
      pos("p1", "Center / first corner"), pos("p2", "Second corner (box only)", "~10 ~10 ~10", { req: false }), num("rad", "Radius (circle only, 1-4)", 4, { min: 1, max: 4 }),
      txt("name", "Name", "area1"), tog("pre", "Preload / preload value", true),
    ], (v) => {
      switch (v.act) {
        case "circle": return `tickingarea add circle ${v.p1} ${v.rad} ${v.name} ${v.pre}`;
        case "box": return `tickingarea add ${v.p1} ${v.p2} ${v.name} ${v.pre}`;
        case "remove": return `tickingarea remove ${v.name}`;
        case "preload": return `tickingarea preload ${v.name} ${v.pre}`;
        case "remove_all": return "tickingarea remove_all";
        default: return "tickingarea list all-dimensions";
      }
    }, { feedback: true }),
  ], { title: "Ticking areas" });
}

export function structureMenu() {
  const rots = ["0_degrees", "90_degrees", "180_degrees", "270_degrees"];
  return M("§aStructures (save / load)", [
    T("Save an area", [
      txt("name", "Structure name", "mybuild", { req: true }), pos("a", "Corner 1", "~ ~ ~"), pos("b", "Corner 2", "~10 ~10 ~10"),
      tog("ents", "Include entities", true), dd("mode", "Save to", [["Memory (lost on restart)", "memory"], ["Disk (permanent)", "disk"]], 1), tog("blocks", "Include blocks", true),
    ], (v) => `structure save ${v.name} ${v.a} ${v.b} ${v.ents} ${v.mode} ${v.blocks}`),
    T("Load a structure", [
      txt("name", "Structure name", "mybuild", { req: true }), pos("pos", "Where"), dd("rot", "Rotation", rots), dd("mir", "Mirror", ["none", "x", "z", "xz"]),
      tog("ents", "Include entities", true), tog("blocks", "Include blocks", true), tog("water", "Waterlogged", false), num("integ", "Integrity (0-100, 100 = all blocks)", 100, { min: 0, max: 100, float: true }),
      txt("seed", "Seed for partial integrity (optional)", ""),
    ], (v) => {
      const tail = `${v.ents} ${v.blocks} ${v.water} ${v.integ}${v.seed ? " " + v.seed : ""}`;
      const head = `structure load ${v.name} ${v.pos} ${v.rot} ${v.mir}`;
      return [[`${head} ${tail}`, `${head} block_by_block 0 ${tail}`]];
    }),
    T("Delete a saved structure", [txt("name", "Structure name", "", { req: true })], (v) => `structure delete ${v.name}`),
  ], { title: "Structures" });
}

export function fogMenu() {
  return M("§7Fog, Camera & Events", [
    T("Fog (every option)", [
      tgt("t", "Player(s)"), dd("act", "Action", ["push", "pop", "remove"]), pick("id", "Fog", FOG_IDS), txt("uid", "Your label for this fog layer", "term_fog", { req: true }),
    ], (v) => (v.act === "push" ? `fog ${v.t} push ${v.id} ${v.uid}` : `fog ${v.t} ${v.act} ${v.uid}`)),
    C("Remove my Terminal fog", "fog @s remove term_fog"),
    T("Camera (every option)", [
      tgt("t", "Player(s)"), dd("act", "Action", [["Fade screen", "fade"], ["Set camera preset", "set"], ["Clear camera", "clear"]]),
      pick("preset", "Camera preset", ["minecraft:first_person", "minecraft:third_person", "minecraft:third_person_front", "minecraft:free"]),
      num("ease", "Ease time in seconds (0 = instant)", 0, { min: 0, float: true }), dd("etype", "Ease type", ["linear", "spring", "in_quad", "out_quad", "in_out_quad", "in_sine", "out_sine", "in_out_sine", "in_cubic", "out_cubic", "in_out_cubic"]),
      pos("cpos", "Camera position (optional)", "", { req: false }), txt("rot", "Rotation 'pitch yaw' (optional)", ""),
      num("fi", "Fade in (s)", 1, { min: 0, float: true }), num("fh", "Fade hold (s)", 1, { min: 0, float: true }), num("fo", "Fade out (s)", 1, { min: 0, float: true }),
      num("r", "Fade color red 0-255", 0, { min: 0, max: 255 }), num("g", "green 0-255", 0, { min: 0, max: 255 }), num("b", "blue 0-255", 0, { min: 0, max: 255 }),
    ], (v) => {
      if (v.act === "fade") return `camera ${v.t} fade time ${v.fi} ${v.fh} ${v.fo} color ${v.r} ${v.g} ${v.b}`;
      if (v.act === "clear") return `camera ${v.t} clear`;
      let c = `camera ${v.t} set ${v.preset}`;
      if (v.ease > 0) c += ` ease ${v.ease} ${v.etype}`;
      if (v.cpos) c += ` pos ${v.cpos}`;
      if (v.rot) c += ` rot ${v.rot}`;
      return c;
    }),
    C("Fade my screen to black and back", "camera @s fade time 1 1 1 color 0 0 0"),
    C("Reset my camera", "camera @s clear"),
    T("Camera shake", [
      tgt("t", "Player(s)"), dd("act", "Action", ["add", "stop"]), num("int", "Intensity (0-4)", 1, { min: 0, max: 4, float: true }), num("secs", "Seconds", 3, { min: 0, float: true }),
      dd("type", "Type", ["positional", "rotational"]),
    ], (v) => (v.act === "stop" ? `camerashake stop ${v.t}` : `camerashake add ${v.t} ${v.int} ${v.secs} ${v.type}`)),
    C("Shake everyone (earthquake, 5s)", "camerashake add @a 2 5 positional"),
    T("Mob events", [dd("ev", "Event", MOB_EVENTS), tog("on", "Enabled", true)], (v) => `mobevent ${v.ev} ${v.on}`),
  ], { title: "Fog, camera, events" });
}

// ---------- soft world border (script based: Bedrock has no /worldborder) ----------
export function loadBorder() {
  if (st.border === undefined || st.border === null) st.border = getJSON("terminal:border", null) || false;
  return st.border;
}
export function borderMenu() {
  return M("§cWorld Border (soft)", [
    A(() => "Status: " + (loadBorder() ? `ON  center ${loadBorder().x}, ${loadBorder().z}  radius ${loadBorder().r}` : "OFF"), (p, back) => back()),
    P("Border ON: center on me, radius 100", (c) => setBorder(c.player, 100)),
    P("Border ON: center on me, radius 500", (c) => setBorder(c.player, 500)),
    P("Border ON: center on me, radius 1000", (c) => setBorder(c.player, 1000)),
    T("Border ON (custom)", [num("r", "Radius in blocks", 250, { min: 5 }), tog("here", "Center on my position (off = center 0,0)", true)], null, {
      run: (v, c) => setBorder(c.player, v.r, v.here),
    }),
    P("Border OFF", (c) => { st.border = false; setJSON("terminal:border", false); notify(c.player, "§e[Terminal] World border OFF"); }),
  ], { title: "World border", body: "Bedrock has no /worldborder command, so this is done by script: players who step outside are pushed back inside (players with the Terminal are not exempt)." });
}
function setBorder(p, r, here = true) {
  const b = { x: here ? Math.floor(p.location.x) : 0, z: here ? Math.floor(p.location.z) : 0, r };
  st.border = b;
  setJSON("terminal:border", b);
  notify(p, `§a[OK] §fborder ON: center ${b.x}, ${b.z} radius ${r}`);
}
"""
FILES['scripts/savepoint.js'] = r"""// Terminal - Save point: remembers a place, your game mode and (optionally) your whole inventory.
// The inventory is stored in a saved structure (two barrels in a far-away loaded spot), so every item keeps its exact data,
// shulker box contents included, and it survives restarts.
import { world, system, say, notify, bar, getJSON, setJSON, runPlain, inventoryOf, modeOf, isAuthorized, short } from "./lib.js";
import { M, P, T, num, dd } from "./forms.js";

const KEY = "term_savepoints";
const STORE = { x: 4000000, y: 120, z: 4000000 };
const EQ = ["Head", "Chest", "Legs", "Feet", "Offhand"];
const mem = new Map(); // fallback when the storage spot cannot load: name -> items (lost on restart)

const all = () => getJSON(KEY, {});
const put = (name, v) => { const a = all(); if (v) a[name] = v; else delete a[name]; setJSON(KEY, a); };
export const getSave = (p) => all()[p.name] || null;
const dflt = { resetInv: true, tpBack: true, prox: false, proxR: 6, proxAct: "send" };
export const cfgOf = (p) => ({ ...dflt, ...((getSave(p) || {}).cfg || {}) });
function setCfg(p, patch) {
  const s = getSave(p) || { cfg: {} };
  s.cfg = { ...dflt, ...(s.cfg || {}), ...patch };
  put(p.name, s);
}
const sname = (p) => "term_sp_" + String(p.name).toLowerCase().replace(/[^a-z0-9]/g, "");

// ---------- the far-away storage spot ----------
function dimO() { return world.getDimension("overworld"); }
function ensureStore(cb) {
  const d = dimO();
  try { d.runCommand(`tickingarea add ${STORE.x - 8} 0 ${STORE.z - 8} ${STORE.x + 8} 0 ${STORE.z + 8} term_store`); } catch (e) { /* already there */ }
  let tries = 0;
  const poll = () => {
    let ok = false;
    try { ok = !!d.getBlock(STORE); } catch (e) { ok = false; }
    if (ok) { cb(true); return; }
    if (++tries > 60) { cb(false); return; }
    system.runTimeout(poll, 5);
  };
  poll();
}
function barrels() {
  const d = dimO();
  const out = [];
  for (const dx of [0, 2]) {
    const loc = { x: STORE.x + dx, y: STORE.y, z: STORE.z };
    const b = d.getBlock(loc);
    b.setType("minecraft:barrel");
    out.push(d.getBlock(loc).getComponent("minecraft:inventory").container);
  }
  return out;
}
function clearBarrels() {
  const d = dimO();
  for (const dx of [0, 2]) { try { d.getBlock({ x: STORE.x + dx, y: STORE.y, z: STORE.z }).setType("minecraft:air"); } catch (e) { /* ignore */ } }
}
function slotsOf(p) {
  const c = inventoryOf(p);
  const list = [];
  for (let i = 0; i < c.size; i++) list.push(c.getItem(i));
  try { const e = p.getComponent("minecraft:equippable"); for (const s of EQ) list.push(e.getEquipment(s)); } catch (x) { for (const s of EQ) { void s; list.push(undefined); } }
  return list; // inventory slots, then Head, Chest, Legs, Feet, Offhand
}
function applySlots(p, list) {
  const c = inventoryOf(p);
  try { c.clearAll(); } catch (e) { for (let i = 0; i < c.size; i++) c.setItem(i, undefined); }
  for (let i = 0; i < c.size; i++) { const it = list[i]; if (it) c.setItem(i, it); }
  try {
    const e = p.getComponent("minecraft:equippable");
    EQ.forEach((s, k) => { try { e.setEquipment(s, list[c.size + k] || undefined); } catch (x) { /* ignore */ } });
  } catch (x) { /* ignore */ }
}

function saveInventory(p, done) {
  const list = slotsOf(p);
  ensureStore((ok) => {
    if (!ok) { mem.set(p.name, list.map((x) => (x ? x.clone() : undefined))); done(false); return; }
    try {
      const [a, b] = barrels();
      list.forEach((it, i) => { const tgt = i < 27 ? a : b; const idx = i < 27 ? i : i - 27; if (it) tgt.setItem(idx, it.clone()); });
      dimO().runCommand(`structure save ${sname(p)} ${STORE.x} ${STORE.y} ${STORE.z} ${STORE.x + 2} ${STORE.y} ${STORE.z} disk`);
      clearBarrels();
      mem.delete(p.name);
      done(true);
    } catch (e) {
      clearBarrels();
      mem.set(p.name, list.map((x) => (x ? x.clone() : undefined)));
      done(false, e);
    }
  });
}
function loadInventory(p, done) {
  const fromMem = () => { const m = mem.get(p.name); if (m) { applySlots(p, m); done(true, "from memory"); } else done(false); };
  ensureStore((ok) => {
    if (!ok) { fromMem(); return; }
    try {
      dimO().runCommand(`structure load ${sname(p)} ${STORE.x} ${STORE.y} ${STORE.z}`);
      const d = dimO();
      const cs = [0, 2].map((dx) => d.getBlock({ x: STORE.x + dx, y: STORE.y, z: STORE.z }).getComponent("minecraft:inventory").container);
      const n = 41;
      const list = [];
      for (let i = 0; i < n; i++) { const it = (i < 27 ? cs[0] : cs[1]).getItem(i < 27 ? i : i - 27); list.push(it ? it.clone() : undefined); }
      clearBarrels();
      // list holds 36 inventory slots then 5 equipment entries; our container may differ in size, so map by position
      const invSize = inventoryOf(p).size;
      const fixed = list.slice(0, invSize).concat(list.slice(36, 41));
      applySlots(p, fixed);
      done(true);
    } catch (e) { clearBarrels(); fromMem(); }
  });
}

// ---------- actions ----------
export function setSavePoint(p) {
  const s = getSave(p) || { cfg: {} };
  s.x = p.location.x; s.y = p.location.y; s.z = p.location.z;
  s.d = short(p.dimension.id);
  try { const r = p.getRotation(); s.rx = r.x; s.ry = r.y; } catch (e) { s.rx = 0; s.ry = 0; }
  s.mode = modeOf(p);
  put(p.name, s);
  notify(p, `§a[Terminal] Save point set at ${Math.round(s.x)}, ${Math.round(s.y)}, ${Math.round(s.z)} (${s.mode})`);
  if (cfgOf(p).resetInv) saveInventory(p, (ok, e) => notify(p, ok ? "§a[Terminal] Inventory saved" : "§e[Terminal] Inventory saved in memory only (storage spot would not load)"));
}
export function goSavePoint(p, why) {
  const s = getSave(p);
  if (!s || s.x === undefined) { say(p, "§e[Terminal] You have no save point yet."); return false; }
  const c = cfgOf(p);
  if (c.tpBack) {
    try { p.teleport({ x: s.x, y: s.y, z: s.z }, { dimension: world.getDimension(s.d), rotation: { x: s.rx || 0, y: s.ry || 0 } }); } catch (e) { runPlain(p, `tp @s ${s.x.toFixed(1)} ${s.y.toFixed(1)} ${s.z.toFixed(1)}`); }
  }
  for (const cmd of [`gamemode ${s.mode} @s`, `gamemode ${({ survival: 0, creative: 1, adventure: 2, spectator: 6 })[s.mode]} @s`]) { if (runPlain(p, cmd)) break; }
  notify(p, "§a[Terminal] Back at your save point" + (why ? " (" + why + ")" : ""));
  if (c.resetInv) loadInventory(p, (ok, how) => { if (!ok) say(p, "§e[Terminal] No saved inventory to restore."); else if (how) say(p, "§e[Terminal] Inventory restored " + how); });
  return true;
}

// ---------- proximity trigger ----------
const cool = new Map();
function proxTick() {
  const a = all();
  const names = Object.keys(a).filter((n) => a[n].cfg && a[n].cfg.prox && a[n].x !== undefined);
  if (!names.length) return;
  const now = system.currentTick;
  const players = world.getPlayers();
  for (const n of names) {
    const s = a[n];
    const owner = players.find((p) => p.name === n);
    if (!owner || !isAuthorized(owner)) continue;
    if ((cool.get(n) || 0) > now) continue;
    const R = s.cfg.proxR || 6;
    const near = (q) => {
      if (short(q.dimension.id) !== s.d) return false;
      return Math.sqrt((q.location.x - s.x) ** 2 + (q.location.y - s.y) ** 2 + (q.location.z - s.z) ** 2) <= R;
    };
    if (near(owner)) continue;
    const intruder = players.find((q) => q.name !== n && near(q));
    if (!intruder) continue;
    cool.set(n, now + 200);
    if ((s.cfg.proxAct || "send") === "warn") say(owner, "§e[Terminal] " + intruder.name + " is near your save point!");
    else goSavePoint(owner, intruder.name + " came near");
  }
}
export function startSavePoint() {
  try { system.runInterval(proxTick, 10); } catch (e) { console.warn("[Terminal] save point watcher unavailable: " + e); }
}

// ---------- menu ----------
const yn = (v) => (v ? "§aYES" : "§cno");
export function savePointMenu() {
  return M("§bSave point  §f(place + game mode + inventory)", [
    P("Set save point HERE (saves location, game mode, inventory)", (c) => setSavePoint(c.player), { noRemember: true, noTarget: true, key: "sp_set" }),
    P("Return to my save point", (c) => { goSavePoint(c.player); }, { noRemember: true, noTarget: true, key: "sp_go" }),
    P((p) => `Resets my inventory when I return: ${yn(cfgOf(p).resetInv)}`, (c) => { setCfg(c.player, { resetInv: !cfgOf(c.player).resetInv }); }, { stay: true, noRemember: true, noTarget: true, key: "sp_inv" }),
    P((p) => `Teleports me back when I return: ${yn(cfgOf(p).tpBack)}`, (c) => { setCfg(c.player, { tpBack: !cfgOf(c.player).tpBack }); }, { stay: true, noRemember: true, noTarget: true, key: "sp_tp" }),
    P((p) => `Trigger when someone goes near it: ${yn(cfgOf(p).prox)}`, (c) => { setCfg(c.player, { prox: !cfgOf(c.player).prox }); }, { stay: true, noRemember: true, noTarget: true, key: "sp_prox" }),
    P((p) => `When triggered: ${cfgOf(p).proxAct === "warn" ? "§eonly WARN me" : "§aSEND me back"}`, (c) => { setCfg(c.player, { proxAct: cfgOf(c.player).proxAct === "warn" ? "send" : "warn" }); }, { stay: true, noRemember: true, noTarget: true, key: "sp_act" }),
    T("How near counts as near", [num("r", "Radius in blocks", 6, { min: 1, max: 64 })], null, { noRemember: true, noTarget: true, run: (v, c) => { setCfg(c.player, { proxR: v.r }); notify(c.player, "§a[Terminal] Trigger radius " + v.r); } }),
    P("Delete my save point", (c) => { put(c.player.name, null); mem.delete(c.player.name); notify(c.player, "§e[Terminal] Save point deleted"); }, { noRemember: true, noTarget: true, confirm: "Delete your save point?" }),
  ], {
    title: "Save point",
    body: (p) => {
      const s = getSave(p);
      return s && s.x !== undefined ? `Saved: ${Math.round(s.x)}, ${Math.round(s.y)}, ${Math.round(s.z)} (${s.d}), mode ${s.mode}` : "No save point yet.";
    },
  });
}
"""
FILES['scripts/search.js'] = r"""// Terminal - command search and favorites (pinned commands).
import { ui, say, notify, getJSON, setJSON } from "./lib.js";
import { M, A, clean, showForm, runNode, vis } from "./forms.js";

const FAV_KEY = "term_favs";
let INDEX = null;

const lab = (node, p) => clean(typeof node.label === "function" ? node.label(p) : node.label).trim();

// Walk the whole menu tree once and remember where every runnable thing lives.
function buildIndex(root, p) {
  const out = [];
  const seen = new Set();
  const walk = (menu, trail, path) => {
    if (seen.has(menu)) return;
    seen.add(menu);
    let items = [];
    try { items = typeof menu.items === "function" ? menu.items(p) : menu.items; } catch (e) { items = []; }
    for (const it of (items || []).filter(Boolean)) {
      if (it.noIndex) continue;
      const name = lab(it, p);
      const dyn = typeof it.label === "function";
      // switches change their label ("...: ON/off"), so they are pinned by a stable key instead of their text
      const keyName = it.key ? "~" + it.key : dyn ? "~" + name.split(/[:\[(]/)[0].trim().slice(0, 40) : name;
      const full = [...path, name];
      const kfull = [...path.map((x) => x), keyName];
      if (it.type === "menu") walk(it, [...trail, menu], full);
      else out.push({ node: it, menu, trail, path: full, key: [...trail.map(() => ""), keyName], kpath: kfull, text: full.join(" > ").toLowerCase(), dynamic: dyn });
    }
  };
  walk(root, [], []);
  return out;
}
export function index(root, p) {
  if (!INDEX) INDEX = buildIndex(root, p);
  return INDEX;
}

function favsOf(p) { const all = getJSON(FAV_KEY, {}); return Array.isArray(all[p.name]) ? all[p.name] : []; }
function saveFavs(p, list) { const all = getJSON(FAV_KEY, {}); all[p.name] = list; setJSON(FAV_KEY, all); }

function matches(idx, q) {
  const words = q.toLowerCase().split(/\s+/).filter(Boolean);
  const scored = [];
  for (const e of idx) {
    if (!words.every((w) => e.text.includes(w))) continue;
    const last = e.path[e.path.length - 1].toLowerCase();
    let sc = 0;
    for (const w of words) { if (last.includes(w)) sc += 2; if (last.startsWith(w)) sc += 1; }
    scored.push([sc, e]);
  }
  scored.sort((a, b) => b[0] - a[0] || a[1].path.join().localeCompare(b[1].path.join()));
  return scored.map((x) => x[1]);
}

const keyOf = (e) => e.kpath.join(" > ");
const pathText = (e) => e.path.slice(0, -1).join(" > ");

// mode: "run" | "pin"
export function searchFlow(p, root, mode = "run", prefill = "") {
  const idx = index(root, p);
  const f = new ui.ModalFormData().title(mode === "pin" ? "Pin a command" : "Search commands")
    .textField("Type part of a command name (e.g. night, effect, tp, kit)", "night vision", prefill)
    .dropdown("When I pick a result", ["Run / open it", "Pin it to my favorites"], mode === "pin" ? 1 : 0);
  showForm(p, f, (res) => {
    const q = String((res.formValues || [])[0] || "").trim();
    const m = (res.formValues || [])[1] === 1 ? "pin" : "run";
    if (!q) { say(p, "§e[Terminal] Type something to search for."); return; }
    const hits = matches(idx, q);
    if (!hits.length) { say(p, `§e[Terminal] Nothing matches "${q}".`); searchFlow(p, root, m, q); return; }
    const shown = hits.slice(0, 40);
    const form = new ui.ActionFormData().title(`${hits.length} result${hits.length === 1 ? "" : "s"}`)
      .body(hits.length > shown.length ? `Showing the best ${shown.length}. Make your search more specific to narrow it.` : (m === "pin" ? "Pick one to pin." : "Pick one to use it."));
    for (const e of shown) form.button(vis(e.path[e.path.length - 1] + "\n§f" + pathText(e)));
    form.button("§f<< New search");
    showForm(p, form, (r) => {
      if (r.selection >= shown.length) { searchFlow(p, root, m, q); return; }
      const e = shown[r.selection];
      if (m === "pin") pin(p, e);
      else runNode(p, e.node, e.menu, e.trail);
    });
  });
}

function pin(p, e) {
  const key = keyOf(e);
  const list = favsOf(p);
  if (list.includes(key)) { notify(p, "§e[Terminal] Already pinned."); return; }
  list.push(key);
  saveFavs(p, list);
  notify(p, "§a[Terminal] Pinned: " + e.path[e.path.length - 1]);
}

export function favoritesMenu(getRoot) {
  const menu = M("§6★ Favorites  §7(your pinned commands)", (p) => {
    const root = getRoot();
    const idx = index(root, p);
    const byKey = new Map(idx.map((e) => [keyOf(e), e]));
    const items = [];
    for (const key of favsOf(p)) {
      const e = byKey.get(key);
      if (!e) continue; // renamed or removed in a newer version
      items.push({ ...e.node, scopeFlag: [...e.trail, e.menu].some((m) => m && m.perPlayer), label: (pp) => "§e★ §f" + lab(e.node, pp) });
    }
    items.push(A("§a+ Pin a command (search for it)", (pp) => searchFlow(pp, getRoot(), "pin"), { noIndex: true }));
    items.push(A("§c- Unpin a command", (pp, back) => unpinFlow(pp, back, getRoot()), { noIndex: true }));
    return items;
  }, { title: "Favorites", noIndex: true });
  // nodes pulled from the index run with the favorites menu as their parent
  return menu;
}

function unpinFlow(p, back, root) {
  const list = favsOf(p);
  if (!list.length) { say(p, "§e[Terminal] You have no pinned commands."); back(); return; }
  const f = new ui.ActionFormData().title("Unpin which?").body("Tap one to remove it from Favorites.");
  for (const k of list) f.button(k.split(" > ").pop().replace(/^~/, "") + "\n§f" + k.split(" > ").slice(0, -1).join(" > "));
  f.button("§8<< Cancel");
  showForm(p, f, (r) => {
    if (r.selection >= list.length) { back(); return; }
    const gone = list.splice(r.selection, 1)[0];
    saveFavs(p, list);
    notify(p, "§a[Terminal] Unpinned: " + gone.split(" > ").pop().replace(/^~/, ""));
    back();
  });
}

export function searchNode(getRoot) {
  return A("§b[Search] Find any command by name", (p) => searchFlow(p, getRoot(), "run"), { noIndex: true });
}
"""
FILES['scripts/sessions.js'] = r"""// Terminal - persistent sessions: timed gamemodes, Ghost Mode, Haunt.
// Everything is stored in world dynamic properties with real-time (Date.now) deadlines, so a timer
// survives relogs and can never be lost the way a plain runTimeout could (the old spectator softlock).
import { world, system, isAuthorized, say, notify, bar, getJSON, setJSON, runPlain, modeOf, snapEffects, applyEffects, short, errText } from "./lib.js";

const KEY = "term_sessions";
const CFG = "term_ghost_cfg";
export const GHOST_FX = [["invisibility", 0], ["night_vision", 0]]; // speed is added with the configured level

const GM_NUM = { survival: 0, creative: 1, adventure: 2, default: 5, spectator: 6 };
export const gmAlts = (mode, sel) => [`gamemode ${mode} ${sel}`, `gamemode ${GM_NUM[mode]} ${sel}`];

// ---------- config ----------
export function cfg() {
  const c = getJSON(CFG, {});
  return {
    dests: Array.isArray(c.dests) ? c.dests : [],
    radius: typeof c.radius === "number" ? c.radius : 6,
    dwell: typeof c.dwell === "number" ? c.dwell : 2, // seconds you must stay inside the radius
    endSpectator: c.endSpectator !== false, // destinations also end plain / timed spectator
    speed: typeof c.speed === "number" ? c.speed : 2,
    relog: c.relog === "keep" ? "keep" : "restore",
    precise: c.precise !== false, // destinations need you on the exact spot (a small box), not just nearby
    area: typeof c.area === "number" ? c.area : 1, // half-width of the box: 1 = 3x3 blocks, 0 = exact block
    matchY: c.matchY !== false, // height must match too
    yTol: typeof c.yTol === "number" ? c.yTol : 2, // blocks above/below that still count
    retMode: ["creative", "survival", "adventure"].includes(c.retMode) ? c.retMode : "creative",
  };
}
export function saveCfg(c) { setJSON(CFG, c); }
export function patchCfg(patch) { const c = cfg(); saveCfg({ ...c, ...patch }); }

export function worldSpawn(p) {
  try {
    if (typeof world.getDefaultSpawnLocation === "function") {
      const s = world.getDefaultSpawnLocation();
      if (s && typeof s.x === "number") return { x: s.x, y: s.y, z: s.z, d: "overworld", n: "World spawn", src: "world" };
    }
  } catch (e) { /* ignore */ }
  try {
    const pl = p || world.getPlayers()[0];
    const sp = pl && typeof pl.getSpawnPoint === "function" ? pl.getSpawnPoint() : null;
    if (sp && typeof sp.x === "number") return { x: sp.x, y: sp.y, z: sp.z, d: short(sp.dimension ? sp.dimension.id : "overworld"), n: "Your spawn point", src: "player" };
  } catch (e) { /* ignore */ }
  return { x: 0, y: 64, z: 0, d: "overworld", n: "0, 0 (default)", src: "fallback" };
}
// the places that end Ghost Mode / spectator; the world spawn is the safe default when you set none
export function destinations(p) {
  const c = cfg();
  return c.dests.length ? c.dests : [worldSpawn(p)];
}

// ---------- session store ----------
function all() { return getJSON(KEY, {}); }
function save(o) { setJSON(KEY, o); }
export function getSession(name) { return all()[name] || null; }
function putSession(name, s) { const o = all(); if (s) o[name] = s; else delete o[name]; save(o); }
export function hasSession(name) { return !!getSession(name); }

const playerByName = (name) => { try { return world.getPlayers({ name })[0] || null; } catch (e) { return null; } };
const fmtSecs = (s) => (s >= 60 ? Math.floor(s / 60) + "m " + (s % 60) + "s" : s + "s");

// ---------- timed gamemode ----------
// Spectator can't use items, so the way back must never depend on the player. If a timed mode is already
// running we keep ITS original return mode, and if the player is already in the target mode we return to the default.
export function startTimedMode(p, mode, secs, retMode) {
  const old = getSession(p.name);
  const now = modeOf(p);
  let ret = retMode && retMode !== "previous" ? retMode : null;
  if (!ret && old && old.gm) ret = old.gm.ret;
  if (!ret && old && old.ghost) ret = old.ghost.origMode;
  if (!ret) ret = now !== mode ? now : cfg().retMode;
  if (ret === mode) ret = cfg().retMode;
  const s = old || {};
  s.gm = { mode, ret, end: Date.now() + secs * 1000 };
  resetArrival(p.name);
  putSession(p.name, s);
  const r = runAlt(p, gmAlts(mode, "@s"));
  if (!r) { delete s.gm; putSession(p.name, Object.keys(s).length ? s : null); say(p, "§c[Terminal] Could not switch to " + mode + "."); return false; }
  notify(p, `§a[Terminal] ${mode} for ${fmtSecs(secs)}, then ${ret}.`);
  return true;
}
function runAlt(p, alts) {
  for (const c of alts) if (runPlain(p, c)) return true;
  return false;
}
function setMode(p, mode) {
  const ok = runAlt(p, gmAlts(mode, "@s")) || runAlt(p, gmAlts(mode, '"' + p.name + '"'));
  if (!ok) say(p, "§c[Terminal] Could not switch you to " + mode + ". Use /gamemode " + mode + " yourself.");
  return ok;
}

// ---------- ghost ----------
export function isGhost(p) { const s = getSession(p.name); return !!(s && s.ghost); }

function ghostEffects(p, secs) {
  const c = cfg();
  const list = [...GHOST_FX, ["speed", c.speed]];
  for (const [id, amp] of list) {
    const cmds = secs
      ? [`effect @s ${id} ${secs} ${amp} true`]
      : [`effect @s ${id} infinite ${amp} true`, `effect @s ${id} 1000000 ${amp} true`];
    for (const cmd of cmds) if (runPlain(p, cmd)) break;
  }
}

// secs: 0/undefined = until you reach a destination or turn it off
export function ghostOn(p, secs) {
  const old = getSession(p.name);
  if (old && old.ghost) {
    // already a ghost: just (re)set the timer, keep the ORIGINAL mode/effects
    old.ghost.end = secs ? Date.now() + secs * 1000 : 0;
    putSession(p.name, old);
    notify(p, secs ? `§b[Terminal] Ghost timer reset: ${fmtSecs(secs)}.` : "§b[Terminal] Ghost timer removed.");
    return true;
  }
  let origMode = modeOf(p);
  if (origMode === "spectator") origMode = (old && old.gm && old.gm.ret) || cfg().retMode; // never "restore" to spectator
  const fx = snapEffects(p);
  const s = old || {};
  s.ghost = { origMode, fx, end: secs ? Date.now() + secs * 1000 : 0, since: Date.now() };
  resetArrival(p.name);
  putSession(p.name, s); // saved BEFORE anything changes, so a crash can't strand the player
  runPlain(p, "effect @s clear");
  ghostEffects(p, 0);
  setMode(p, "spectator");
  notify(p, "§b[Terminal] Ghost Mode ON" + (secs ? ` (${fmtSecs(secs)})` : "") + ". Fly to a destination to end it.");
  return true;
}

export function ghostOff(p, why) {
  const s = getSession(p.name);
  if (!s || !s.ghost) return false;
  const g = s.ghost;
  delete s.ghost;
  const hadHaunt = !!s.haunt;
  delete s.haunt;
  // a running timed gamemode (from before / during the ghost) must not fight the restore
  delete s.gm;
  putSession(p.name, Object.keys(s).length ? s : null);
  runPlain(p, "effect @s clear");
  if (g.fx) applyEffects(p, g.fx);
  else for (const [id] of [...GHOST_FX, ["speed"]]) runPlain(p, `effect @s ${id} 0`);
  const mode = g.origMode && g.origMode !== "spectator" ? g.origMode : cfg().retMode;
  setMode(p, mode);
  notify(p, "§b[Terminal] Ghost Mode OFF" + (why ? " (" + why + ")" : "") + " -> " + mode + (hadHaunt ? "" : ""));
  return true;
}

// ---------- haunt ----------
export function hauntStart(p, targetName, secs, endGhost) {
  const t = playerByName(targetName);
  if (!t) { say(p, "§c[Terminal] " + targetName + " is not online."); return false; }
  const sx = getSession(p.name);
  if (!(sx && sx.ghost)) ghostOn(p, 0);
  const s = getSession(p.name) || {};
  if (!s.ghost) return false;
  const loc = p.location;
  s.haunt = { target: t.name, end: Date.now() + secs * 1000, endGhost: endGhost !== false, origin: { x: loc.x, y: loc.y, z: loc.z, d: short(p.dimension.id) } };
  putSession(p.name, s);
  try { p.teleport(t.location, { dimension: t.dimension }); } catch (e) {
    if (!runPlain(p, `tp @s ${'"' + t.name + '"'}`)) { say(p, "§c[Terminal] Could not teleport to " + t.name + ": " + errText(e)); delete s.haunt; putSession(p.name, s); return false; }
  }
  notify(p, `§5[Terminal] Haunting ${t.name} for ${fmtSecs(secs)}, then you return.`);
  return true;
}
export function hauntEnd(p, why) {
  const s = getSession(p.name);
  if (!s || !s.haunt) return false;
  const h = s.haunt;
  delete s.haunt;
  putSession(p.name, s);
  try { p.teleport({ x: h.origin.x, y: h.origin.y, z: h.origin.z }, { dimension: world.getDimension(h.origin.d) }); } catch (e) {
    runPlain(p, `tp @s ${h.origin.x.toFixed(1)} ${h.origin.y.toFixed(1)} ${h.origin.z.toFixed(1)}`);
  }
  notify(p, "§5[Terminal] Haunt over" + (why ? " (" + why + ")" : "") + " - back where you started.");
  if (h.endGhost) ghostOff(p, "haunt ended");
  return true;
}

// ---------- the loop ----------
// Height is ignored (you fly there, you do not have to match its y) unless a destination says matchY.
function distTo(p, d) {
  const l = p.location;
  const dx = l.x - d.x, dz = l.z - d.z;
  const dy = d.y !== null && d.y !== undefined ? l.y - d.y : 0;
  return Math.sqrt(dx * dx + dz * dz + (d.matchY || cfg().matchY ? dy * dy : 0));
}
// Is the player on the spot? Real saved spots use the precise box (default 3x3, height matched within yTol);
// the world-spawn safety net always uses the loose radius so Ghost Mode can never get stuck.
function insideOf(p, d, c) {
  const l = p.location;
  const real = !d.src;
  if (real && c.precise) {
    const a = c.area;
    const okx = Math.floor(l.x) >= Math.floor(d.x) - a && Math.floor(l.x) <= Math.floor(d.x) + a;
    const okz = Math.floor(l.z) >= Math.floor(d.z) - a && Math.floor(l.z) <= Math.floor(d.z) + a;
    const wantY = d.matchY !== undefined ? d.matchY : c.matchY;
    const oky = !wantY || d.y === null || d.y === undefined || Math.abs(l.y - d.y) <= c.yTol;
    return okx && okz && oky;
  }
  const dx = l.x - d.x, dz = l.z - d.z;
  const dy = real && (d.matchY !== undefined ? d.matchY : c.matchY) && d.y !== undefined && d.y !== null ? l.y - d.y : 0;
  return Math.sqrt(dx * dx + dz * dz + dy * dy) <= c.radius;
}
export function nearest(p) {
  const dim = short(p.dimension.id);
  const c = cfg();
  let best = null;
  for (const d of destinations(p)) {
    if (d.d && d.d !== dim) continue;
    const dist = distTo(p, d);
    const inside = insideOf(p, d, c);
    if (!best || (inside && !best.inside) || (inside === best.inside && dist < best.dist)) best = { d, dist, inside };
  }
  return best;
}
// You only "arrive" when you were outside the radius first (so passing by or starting nearby never triggers it)
// and then stay inside it for the dwell time.
const track = new Map(); // name -> {armed, inSince}
export function resetArrival(name) { track.delete(name); }
function arrival(p, now) {
  const c = cfg();
  let t = track.get(p.name);
  if (!t) { t = { armed: false, inSince: 0 }; track.set(p.name, t); }
  const n = nearest(p);
  if (!n || !n.inside) { t.armed = true; t.inSince = 0; return null; }
  if (!t.armed) return null;
  if (!t.inSince) t.inSince = now;
  const left = Math.ceil((c.dwell * 1000 - (now - t.inSince)) / 1000);
  if (left <= 0) { t.armed = false; t.inSince = 0; return n.d; }
  bar(p, "§bArriving at " + (n.d.n || "destination") + "... stay put " + left + "s");
  return null;
}
const compass = (p, n) => (n ? "  " + (n.d.n || "dest") + " " + Math.round(n.dist) + "m" : "");

export function tickSessions() {
  const o = all();
  const now = Date.now();
  for (const name of Object.keys(o)) {
    const p = playerByName(name);
    if (!p) continue; // offline: handled when they come back
    try { tickOne(p, o[name], now); } catch (e) { /* never let one player break the loop */ }
  }
  // plain spectator (no Terminal session): destinations still lead you out
  let specs = [];
  try { specs = world.getPlayers({ gameMode: "spectator" }); } catch (e) { specs = []; }
  const seen = new Set();
  if (cfg().endSpectator) {
    for (const p of specs) {
      seen.add(p.name);
      if (o[p.name] || !isAuthorized(p)) continue;
      try {
        const d = arrival(p, now);
        if (d) { setMode(p, cfg().retMode); notify(p, "§b[Terminal] Reached " + (d.n || "destination") + " - out of spectator."); }
      } catch (e) { /* ignore */ }
    }
  }
  for (const name of [...track.keys()]) { if (!seen.has(name) && !o[name]) track.delete(name); }
}
function tickOne(p, s, now) {
  if (s.haunt) {
    const left = Math.ceil((s.haunt.end - now) / 1000);
    if (left <= 0) { hauntEnd(p, "time up"); return; }
    if (!playerByName(s.haunt.target)) { hauntEnd(p, s.haunt.target + " left"); return; }
    bar(p, `§5Haunting ${s.haunt.target}  ${fmtSecs(left)}`);
    return;
  }
  if (s.ghost) {
    if (s.ghost.end && now >= s.ghost.end) { ghostOff(p, "time up"); return; }
    const d = arrival(p, now);
    if (d) { ghostOff(p, "reached " + (d.n || "destination")); return; }
    if (!(track.get(p.name) || {}).inSince) bar(p, "§b[Ghost]" + (s.ghost.end ? " " + fmtSecs(Math.max(0, Math.ceil((s.ghost.end - now) / 1000))) : "") + compass(p, nearest(p)));
    return;
  }
  if (s.gm) {
    if (now >= s.gm.end) {
      const ret = s.gm.ret;
      delete s.gm;
      putSession(p.name, Object.keys(s).length ? s : null);
      setMode(p, ret);
      say(p, "§e[Terminal] timed mode ended -> " + ret);
      return;
    }
    if (s.gm.mode === "spectator") {
      if (cfg().endSpectator) {
        const d = arrival(p, now);
        if (d) {
          const ret = s.gm.ret;
          delete s.gm;
          putSession(p.name, Object.keys(s).length ? s : null);
          setMode(p, ret);
          notify(p, "§b[Terminal] Reached " + (d.n || "destination") + " - out of spectator.");
          return;
        }
      }
      if (!(track.get(p.name) || {}).inSince) bar(p, "§f[Spectator] " + fmtSecs(Math.max(0, Math.ceil((s.gm.end - now) / 1000))) + " left" + compass(p, nearest(p)));
    }
  }
}

// ---------- relog ----------
export function onJoin(p) {
  const s = getSession(p.name);
  if (!s) return;
  const now = Date.now();
  if (s.haunt) { hauntEnd(p, "you were offline"); }
  const s2 = getSession(p.name);
  if (!s2) return;
  if (s2.ghost) {
    if (s2.ghost.end && now >= s2.ghost.end) ghostOff(p, "time up while away");
    else if (cfg().relog === "keep") {
      runPlain(p, "effect @s clear"); ghostEffects(p, 0); setMode(p, "spectator");
      say(p, "§b[Terminal] Still a ghost (kept across relog). Fly to a destination, or type !unghost in chat.");
    } else ghostOff(p, "relog");
    return;
  }
  if (s2.gm && now >= s2.gm.end) {
    const ret = s2.gm.ret;
    delete s2.gm;
    putSession(p.name, Object.keys(s2).length ? s2 : null);
    setMode(p, ret);
  }
}

// last-resort escapes that do not need an item, a menu or op status
export function rescue(p) {
  const s = getSession(p.name);
  let did = false;
  if (s && s.haunt) did = hauntEnd(p, "rescue") || did;
  if (getSession(p.name) && getSession(p.name).ghost) did = ghostOff(p, "rescue") || did;
  const t = getSession(p.name);
  if (t && t.gm) { const r = t.gm.ret; putSession(p.name, null); setMode(p, r); did = true; }
  return did;
}

export function status(p) {
  const s = getSession(p.name);
  if (!s) return "No ghost or timed mode is active.";
  const now = Date.now();
  const rows = [];
  if (s.ghost) rows.push("Ghost Mode ON; returns to " + s.ghost.origMode + (s.ghost.end ? ", " + fmtSecs(Math.max(0, Math.ceil((s.ghost.end - now) / 1000))) + " left" : ", no timer"));
  if (s.haunt) rows.push("Haunting " + s.haunt.target + ", " + fmtSecs(Math.max(0, Math.ceil((s.haunt.end - now) / 1000))) + " left");
  if (s.gm) rows.push("Timed " + s.gm.mode + " -> " + s.gm.ret + ", " + fmtSecs(Math.max(0, Math.ceil((s.gm.end - now) / 1000))) + " left");
  return rows.join("\n");
}

export function startLoop() {
  try { system.runInterval(tickSessions, 10); } catch (e) { console.warn("[Terminal] session loop unavailable: " + e); }
}
"""
FILES['scripts/special.js'] = r"""// Terminal - Special features: mob transform + gadgets. Stable APIs only; every call that might be missing is wrapped.
// Messages here go straight to the player (not through the Terminal's "quiet" routing), because people who are only
// allowed Special Features are not Terminal admins.
import { world, system, mc, getJSON, setJSON, isAuthorized, short, norm, inventoryOf, heldItem } from "./lib.js";
import { M, P, T, dd, txt, num } from "./forms.js";
import { hideArmor, returnArmor } from "./auto.js";

const msg = (p, m) => { try { p.onScreenDisplay.setActionBar(m); } catch (e) { try { p.sendMessage(m); } catch (x) { /* ignore */ } } };
const chat = (p, m) => { try { p.sendMessage(m); } catch (e) { /* ignore */ } };

// ---------------- access policy ----------------
const AKEY = "term_access";
export const accessCfg = () => ({ mode: "nobody", list: [], tag: "terminal_special", ...getJSON(AKEY, {}) });
const setAccess = (patch) => setJSON(AKEY, { ...accessCfg(), ...patch });
export function specialAccess(p) {
  if (isAuthorized(p)) return true;
  const a = accessCfg();
  try {
    if (a.mode === "everyone") return true;
    if (a.mode === "list") return a.list.includes(p.name.toLowerCase());
    if (a.mode === "tag") return p.hasTag(a.tag);
  } catch (e) { /* ignore */ }
  return false;
}
const MODES = { nobody: "Nobody (only Terminal admins)", everyone: "Everyone", list: "Only the players I name", tag: "Only players with a tag" };
function accessMenu() {
  return M("§cWho can use Special Features", [
    ...Object.keys(MODES).map((k) => P(() => (accessCfg().mode === k ? "§a> " : "") + MODES[k], (c) => { setAccess({ mode: k }); chat(c.player, "§a[Terminal] Special Features access: " + MODES[k]); }, { stay: true, noRemember: true, noTarget: true, key: "acc_" + k })),
    T("Add a player to the list", [txt("n", "Player name", "", { req: true })], null, { noRemember: true, noTarget: true, run: (v, c) => { const a = accessCfg(); const n = v.n.toLowerCase(); if (!a.list.includes(n)) a.list.push(n); setAccess({ list: a.list }); chat(c.player, "§a[Terminal] List: " + a.list.join(", ")); } }),
    T("Remove a player from the list", [txt("n", "Player name", "", { req: true })], null, { noRemember: true, noTarget: true, run: (v, c) => { const a = accessCfg(); setAccess({ list: a.list.filter((x) => x !== v.n.toLowerCase()) }); chat(c.player, "§e[Terminal] Removed"); } }),
    T("Set the tag for 'Only players with a tag'", [txt("t", "Tag", accessCfg().tag, { req: true })], null, { noRemember: true, noTarget: true, run: (v, c) => { setAccess({ tag: v.t }); chat(c.player, "§a[Terminal] Tag: " + v.t + "   (give it with /tag <player> add " + v.t + ")"); } }),
  ], { title: "Special Features access", body: () => { const a = accessCfg(); return "Now: " + MODES[a.mode] + "\nNamed players: " + (a.list.join(", ") || "(none)") + "\nTag: " + a.tag + "\n\nThe Terminal itself is always only for you and terminal_admin players. Others who are allowed see ONLY the Special Features menu when they use the item."; } });
}

// ---------------- mob table ----------------
const MOBS = ["zombie", "skeleton", "creeper", "spider", "cave_spider", "enderman", "blaze", "ghast", "wither_skeleton", "witch", "slime", "magma_cube", "phantom", "drowned", "husk", "stray", "pillager", "vindicator", "evoker", "ravager", "iron_golem", "snow_golem", "wolf", "cat", "ocelot", "fox", "horse", "pig", "cow", "sheep", "chicken", "rabbit", "bat", "parrot", "bee", "allay", "squid", "dolphin", "turtle", "axolotl", "frog", "goat", "llama", "panda", "polar_bear", "villager", "guardian", "shulker", "vex", "warden", "piglin", "hoglin", "strider", "silverfish", "endermite", "camel", "sniffer", "armadillo", "breeze", "bogged", "wither", "ender_dragon"];
const TYPE = (id) => (String(id).includes(":") ? String(id) : "minecraft:" + id);
const has = (arr, id) => arr.includes(id);
const FIRE = ["blaze", "ghast", "magma_cube", "strider", "wither_skeleton", "zombie_pigman", "zombified_piglin", "wither", "piglin", "hoglin", "piglin_brute", "ender_dragon"];
const WATER = ["squid", "glow_squid", "dolphin", "turtle", "axolotl", "guardian", "elder_guardian", "drowned", "cod", "salmon", "pufferfish", "tropical_fish", "fish"];
const FLY = ["bat", "parrot", "allay", "bee", "vex", "phantom", "ghast", "blaze", "wither", "ender_dragon", "breeze"];
const FAST = ["cat", "ocelot", "horse", "donkey", "mule", "wolf", "fox", "rabbit", "spider", "cave_spider", "camel", "dolphin"];
const JUMPY = ["rabbit", "frog", "goat", "slime", "magma_cube", "horse", "llama", "spider", "cave_spider", "sniffer"];
const TANK = ["iron_golem", "ravager", "warden", "polar_bear", "hoglin", "ender_dragon", "wither", "panda", "sniffer", "camel", "goat"];
const DARK = ["zombie", "husk", "drowned", "skeleton", "stray", "bogged", "spider", "cave_spider", "enderman", "creeper", "witch", "phantom", "wither_skeleton", "warden", "bat", "silverfish", "endermite", "vex", "cat", "ocelot", "wolf", "fox", "axolotl", "glow_squid", "squid", "guardian", "slime", "magma_cube"];
const PROJ = {
  skeleton: ["arrow", 3], stray: ["arrow", 3], bogged: ["arrow", 3], pillager: ["arrow", 3],
  blaze: ["small_fireball", 1.6], ghast: ["fireball", 1.4], wither: ["wither_skull", 1.6], snow_golem: ["snowball", 1.8], witch: ["splash_potion", 1.2],
  shulker: ["shulker_bullet", 1.2], llama: ["llama_spit", 1.5], ender_dragon: ["dragon_fireball", 1.4], breeze: ["wind_charge_projectile", 1.5], guardian: ["small_fireball", 1.5], evoker: ["evocation_fang", 0],
};
function effectsFor(id) {
  const e = [["speed", 0]];
  e.length = 0;
  if (has(DARK, id)) e.push(["night_vision", 0]);
  if (has(FIRE, id)) e.push(["fire_resistance", 0]);
  if (has(WATER, id)) { e.push(["water_breathing", 0]); e.push(["dolphins_grace", 0]); }
  if (has(FLY, id)) { e.push(["slow_falling", 0]); e.push(["jump_boost", 3]); }
  if (has(FAST, id)) e.push(["speed", 1]);
  if (has(JUMPY, id) && !has(FLY, id)) e.push(["jump_boost", 2]);
  if (has(TANK, id)) { e.push(["resistance", 1]); e.push(["strength", 1]); }
  if (id === "creeper" || id === "enderman" || id === "silverfish") e.push(["speed", 0]);
  if (id === "slime" || id === "magma_cube") e.push(["jump_boost", 3]);
  return e;
}
const ability = (id) => {
  if (id === "creeper") return "explode (sneak + use the Ability stick)";
  if (id === "enderman") return "blink forward";
  if (id === "ghast" || id === "blaze" || id === "wither" || id === "ender_dragon" || has(Object.keys(PROJ), id)) return "shoot";
  if (id === "iron_golem" || id === "ravager" || id === "warden") return "ground slam";
  if (id === "evoker") return "summon fangs";
  if (id === "bat" || id === "parrot" || has(FLY, id)) return "short flight burst";
  if (id === "spider" || id === "cave_spider") return "leap";
  return "roar / mob sound";
};

// ---------------- transform ----------------
const XF = new Map(); // player name -> { id, puppet, nick, tick }
const PTAG = "term_puppet";
const ABILITY_LORE = "§8TG:ability";
const GM = (p) => { try { return p.getGameMode ? p.getGameMode() : undefined; } catch (e) { return undefined; } };
void GM;

function untransform(p, quiet) {
  const x = XF.get(p.name);
  XF.delete(p.name);
  try { if (x && x.puppet) x.puppet.remove(); } catch (e) { /* ignore */ }
  try { p.removeTag("term_xf"); } catch (e) { /* ignore */ }
  try { p.nameTag = x && x.nick !== undefined ? x.nick : ""; } catch (e) { /* ignore */ }
  try { p.removeEffect("invisibility"); } catch (e) { /* ignore */ }
  if (x) for (const [id] of x.fx) { try { p.removeEffect(id); } catch (e) { /* ignore */ } }
  try { returnArmor(p); } catch (e) { /* ignore */ }
  try { const c = inventoryOf(p); for (let i = 0; i < c.size; i++) { const it = c.getItem(i); if (it && isAbility(it)) c.setItem(i, undefined); } } catch (e) { /* ignore */ }
  if (!quiet && x) msg(p, "§e[Terminal] You are yourself again");
}
const isAbility = (it) => { try { return it.getLore().includes(ABILITY_LORE); } catch (e) { return false; } };

export function transform(p, mob) {
  const id = short(mob || "").trim().toLowerCase();
  if (!id) { untransform(p); return; }
  if (XF.has(p.name)) untransform(p, true);
  const type = TYPE(id);
  let puppet;
  try { puppet = p.dimension.spawnEntity(type, p.location); } catch (e) { chat(p, "§c[Terminal] Cannot become '" + id + "' (not a spawnable mob here)"); return; }
  try { puppet.addTag(PTAG); puppet.addTag("term_owner_" + p.name); } catch (e) { /* ignore */ }
  try { puppet.nameTag = "§r"; } catch (e) { /* ignore */ } // named mobs never despawn; this name draws as nothing
  try { puppet.addEffect("weakness", 20000000, { amplifier: 255, showParticles: false }); } catch (e) { /* ignore */ }
  const nick = (() => { try { return p.nameTag; } catch (e) { return ""; } })();
  try { p.nameTag = "§r"; } catch (e) { /* ignore */ }
  try { p.addEffect("invisibility", 20000000, { amplifier: 0, showParticles: false }); } catch (e) { /* ignore */ }
  const fx = effectsFor(id);
  for (const [e, a] of fx) { try { p.addEffect(e, 20000000, { amplifier: a, showParticles: false }); } catch (x) { /* ignore */ } }
  try { hideArmor(p, true); } catch (e) { /* ignore */ }
  try { p.addTag("term_xf"); } catch (e) { /* ignore */ }
  // the Ability stick
  try {
    const s = new mc.ItemStack("minecraft:stick", 1);
    s.nameTag = "§bAbility: " + ability(id);
    s.setLore([ABILITY_LORE]);
    s.lockMode = "slot";
    s.keepOnDeath = false;
    inventoryOf(p).addItem(s);
  } catch (e) { /* ignore */ }
  XF.set(p.name, { id, puppet, nick, fx, last: 0 });
  msg(p, "§a[Terminal] You are now a " + id.replace(/_/g, " ") + " - ability: " + ability(id));
}

function follow() {
  for (const [name, x] of [...XF.entries()]) {
    const p = world.getPlayers({ name })[0];
    if (!p) { try { x.puppet.remove(); } catch (e) { /* ignore */ } XF.delete(name); continue; }
    try {
      let pu = x.puppet;
      let valid = true;
      try { valid = pu.isValid === undefined ? true : (typeof pu.isValid === "function" ? pu.isValid() : pu.isValid); } catch (e) { valid = false; }
      if (!valid) { x.puppet = p.dimension.spawnEntity(TYPE(x.id), p.location); pu = x.puppet; try { pu.addTag(PTAG); pu.nameTag = "§r"; pu.addEffect("weakness", 20000000, { amplifier: 255, showParticles: false }); } catch (e) { /* ignore */ } }
      let rot;
      try { rot = p.getRotation(); } catch (e) { rot = undefined; }
      pu.teleport(p.location, { dimension: p.dimension, rotation: rot, keepVelocity: false });
      try { pu.getComponent("minecraft:health").resetToMaxValue(); } catch (e) { /* ignore */ }
      if (x.id === "creeper") { try { pu.triggerEvent("minecraft:stop_exploding"); } catch (e) { /* ignore */ } }
      // flyers hover while sneaking in the air
      if (has(FLY, x.id)) {
        try { if (p.isSneaking && !p.isOnGround) p.applyKnockback(0, 0, 0, 0.06); } catch (e) { /* ignore */ }
      }
    } catch (e) { /* ignore: one bad tick */ }
  }
}

function hurt(ev) {
  try {
    const h = ev.hurtEntity;
    if (!h || !h.hasTag || !h.hasTag(PTAG)) return;
    const tag = h.getTags().find((t) => t.startsWith("term_owner_"));
    if (!tag) return;
    const o = world.getPlayers({ name: tag.slice(11) })[0];
    if (o && ev.damage > 0) o.applyDamage(ev.damage);
  } catch (e) { /* ignore */ }
}

function abilityUse(p) {
  const x = XF.get(p.name);
  if (!x) return;
  const id = x.id;
  const now = system.currentTick;
  if (now - x.last < 8) return;
  x.last = now;
  const d = p.getViewDirection();
  const eye = { x: p.location.x, y: p.location.y + 1.5, z: p.location.z };
  const dim = p.dimension;
  const fwd = (k) => ({ x: d.x * k, y: d.y * k, z: d.z * k });
  try {
    if (id === "creeper") {
      if (p.isSneaking) { dim.createExplosion(p.location, 3, { breaksBlocks: true }); untransform(p, true); try { p.kill(); } catch (e) { /* ignore */ } }
      else dim.playSound ? dim.playSound("random.fuse", p.location) : 0;
    } else if (id === "enderman") {
      p.teleport({ x: eye.x + d.x * 14, y: Math.max(-60, eye.y + d.y * 14 - 1.5), z: eye.z + d.z * 14 });
      dim.spawnParticle && dim.spawnParticle("minecraft:portal_directional", p.location);
    } else if (PROJ[id]) {
      const [pr, sp] = PROJ[id];
      if (pr === "evocation_fang") { for (let i = 1; i <= 8; i++) { try { dim.spawnEntity("minecraft:evocation_fang", { x: p.location.x + d.x * i * 1.2, y: p.location.y, z: p.location.z + d.z * i * 1.2 }); } catch (e) { /* ignore */ } } return; }
      const pj = dim.spawnEntity("minecraft:" + pr, { x: eye.x + d.x * 1.5, y: eye.y + d.y * 1.5, z: eye.z + d.z * 1.5 });
      try { pj.getComponent("minecraft:projectile").owner = p; } catch (e) { /* ignore */ }
      try { pj.getComponent("minecraft:projectile").shoot(fwd(sp)); } catch (e) { try { pj.applyImpulse(fwd(sp * 0.6)); } catch (x2) { /* ignore */ } }
    } else if (id === "iron_golem" || id === "ravager" || id === "warden") {
      for (const e of dim.getEntities({ location: p.location, maxDistance: 5, excludeTypes: ["minecraft:item", "minecraft:xp_orb"] })) {
        if (e.id === p.id || e.hasTag(PTAG)) continue;
        try { e.applyDamage(6, { cause: "entityAttack", damagingEntity: p }); } catch (x3) { try { e.applyDamage(6); } catch (x4) { /* ignore */ } }
        try { e.applyKnockback(e.location.x - p.location.x, e.location.z - p.location.z, 2.2, 0.9); } catch (x5) { /* ignore */ }
      }
    } else if (id === "spider" || id === "cave_spider") {
      p.applyKnockback(d.x, d.z, 1.6, 0.6);
    } else if (has(FLY, id)) {
      p.applyKnockback(d.x, d.z, 0.8, Math.max(0.5, d.y + 0.7));
    } else {
      dim.playSound && dim.playSound("mob." + id + ".say", p.location);
    }
  } catch (e) { /* ignore */ }
}

// ---------------- gadgets ----------------
const GADGETS = {
  blink: { item: "blaze_rod", name: "§bBlink Rod", info: "Right-click: teleport 25 blocks where you look" },
  grapple: { item: "lead", name: "§aGrapple Hook", info: "Right-click: pull yourself toward the block you look at" },
  strike: { item: "fire_charge", name: "§cOrbital Strike", info: "Right-click: lightning + explosion where you look" },
  rewind: { item: "clock", name: "§eTime Rewind", info: "Right-click: go back to where (and how healthy) you were 10 seconds ago" },
  boost: { item: "feather", name: "§fMoon Jump / Super Boost", info: "Right-click: launch forward and up; you take no fall damage for a moment" },
};
const GKEY = "§8TG:";
const gadgetOf = (it) => { try { const l = it.getLore().find((x) => x.startsWith(GKEY)); return l ? l.slice(GKEY.length) : null; } catch (e) { return null; } };
export function giveGadget(p, k) {
  const g = GADGETS[k];
  try {
    const s = new mc.ItemStack("minecraft:" + g.item, 1);
    s.nameTag = g.name;
    s.setLore([GKEY + k, "§7" + g.info]);
    inventoryOf(p).addItem(s);
    msg(p, "§a[Terminal] " + g.name.replace(/§./g, "") + ": " + g.info);
  } catch (e) { chat(p, "§c[Terminal] Could not give the gadget (inventory full?)"); }
}
function ray(p, max) {
  try {
    const h = p.getBlockFromViewDirection({ maxDistance: max });
    if (h && h.block) return { x: h.block.location.x + 0.5, y: h.block.location.y + 1, z: h.block.location.z + 0.5, hit: true, face: h.face };
  } catch (e) { /* ignore */ }
  const d = p.getViewDirection();
  return { x: p.location.x + d.x * max, y: p.location.y + 1.5 + d.y * max, z: p.location.z + d.z * max, hit: false };
}
const hist = new Map(); // name -> [{x,y,z,d,h}]
function record() {
  for (const p of world.getPlayers()) {
    if (!(specialAccess(p))) continue;
    let a = hist.get(p.name);
    if (!a) { a = []; hist.set(p.name, a); }
    let hp = 20;
    try { hp = p.getComponent("minecraft:health").currentValue; } catch (e) { /* ignore */ }
    a.push({ x: p.location.x, y: p.location.y, z: p.location.z, d: p.dimension.id, h: hp });
    if (a.length > 11) a.shift();
  }
}
function gadgetUse(p, k) {
  const now = system.currentTick;
  const lk = "g" + k;
  const memo = (gadgetUse.memo || (gadgetUse.memo = new Map()));
  if (now - (memo.get(p.name + lk) || -99) < 6) return;
  memo.set(p.name + lk, now);
  const d = p.getViewDirection();
  try {
    if (k === "blink") {
      const r = ray(p, 25);
      const y = r.hit ? r.y : r.y - 1.5;
      p.teleport({ x: r.x - (r.hit ? d.x * 0.6 : 0), y, z: r.z - (r.hit ? d.z * 0.6 : 0) });
    } else if (k === "grapple") {
      const r = ray(p, 60);
      const dx = r.x - p.location.x, dy = r.y - p.location.y, dz = r.z - p.location.z;
      const L = Math.sqrt(dx * dx + dy * dy + dz * dz) || 1;
      const sp = Math.min(3.2, 0.8 + L / 14);
      p.applyKnockback(dx / L, dz / L, sp * 1.1, Math.max(0.35, (dy / L) * sp));
      p.addEffect("slow_falling", 60, { amplifier: 0, showParticles: false });
    } else if (k === "strike") {
      const r = ray(p, 120);
      const loc = { x: r.x, y: r.y, z: r.z };
      p.dimension.spawnEntity("minecraft:lightning_bolt", loc);
      p.dimension.createExplosion(loc, 5, { breaksBlocks: true, causesFire: false });
    } else if (k === "rewind") {
      const a = hist.get(p.name);
      const t = a && a[0];
      if (!t) { msg(p, "§e[Terminal] Nothing recorded yet"); return; }
      p.teleport({ x: t.x, y: t.y, z: t.z }, { dimension: world.getDimension(t.d) });
      try { p.getComponent("minecraft:health").setCurrentValue(Math.max(1, t.h)); } catch (e) { /* ignore */ }
      hist.set(p.name, []);
    } else if (k === "boost") {
      p.applyKnockback(d.x, d.z, 2.4, 1.2);
      p.addEffect("slow_falling", 120, { amplifier: 0, showParticles: false });
      p.addEffect("resistance", 100, { amplifier: 4, showParticles: false });
    }
  } catch (e) { /* ignore */ }
}

// ---------------- toggles: magnet, vein miner, x-ray, moon gravity ----------------
const TKEY = "term_special";
const tog_ = () => getJSON(TKEY, {});
const flag = (p, k) => !!((tog_()[p.name] || {})[k]);
const setFlag = (p, k, v) => { const a = tog_(); a[p.name] = { ...(a[p.name] || {}), [k]: v }; setJSON(TKEY, a); };
const ORES = /(_ore$|ancient_debris|^minecraft:(raw_.*_block))/;
const LOGS = /(_log$|_stem$|_wood$|^minecraft:(mangrove_roots))/;
let tickN = 0;
function toggled() {
  tickN += 5;
  const a = tog_();
  const names = Object.keys(a).filter((n) => Object.values(a[n]).some(Boolean));
  if (!names.length) return;
  for (const n of names) {
    const p = world.getPlayers({ name: n })[0];
    if (!p || !specialAccess(p)) continue;
    const f = a[n];
    try {
      if (f.magnet) {
        for (const it of p.dimension.getEntities({ location: p.location, maxDistance: 14, type: "minecraft:item" })) {
          const dx = p.location.x - it.location.x, dy = p.location.y + 0.5 - it.location.y, dz = p.location.z - it.location.z;
          const L = Math.sqrt(dx * dx + dy * dy + dz * dz);
          if (L < 1.2) continue;
          try { it.applyImpulse({ x: (dx / L) * 0.25, y: (dy / L) * 0.25 + 0.04, z: (dz / L) * 0.25 }); } catch (e) { try { it.teleport({ x: p.location.x, y: p.location.y + 0.3, z: p.location.z }); } catch (x) { /* ignore */ } }
        }
      }
      if (f.moon) { p.addEffect("jump_boost", 30, { amplifier: 4, showParticles: false }); p.addEffect("slow_falling", 30, { amplifier: 0, showParticles: false }); }
      if (f.xray && tickN % 20 === 0) xray(p);
    } catch (e) { /* ignore */ }
  }
}
function xray(p) {
  const found = new Map();
  const c = p.location;
  const R = 12;
  const best = {};
  for (let x = -R; x <= R; x += 1) for (let y = -R; y <= R; y += 1) for (let z = -R; z <= R; z += 1) {
    if (x * x + y * y + z * z > R * R) continue;
    let b;
    try { b = p.dimension.getBlock({ x: Math.floor(c.x) + x, y: Math.floor(c.y) + y, z: Math.floor(c.z) + z }); } catch (e) { continue; }
    if (!b || !ORES.test(b.typeId)) continue;
    const k = short(b.typeId).replace(/_ore$/, "").replace(/^deepslate_/, "");
    found.set(k, (found.get(k) || 0) + 1);
    const dist = Math.sqrt(x * x + y * y + z * z);
    if (!best[k] || dist < best[k].d) best[k] = { d: dist, x, y, z };
  }
  if (!found.size) { msg(p, "§7X-ray: no ore within 12 blocks"); return; }
  const arrow = (b) => { const a = Math.atan2(b.x, b.z); const dirs = ["S", "SW", "W", "NW", "N", "NE", "E", "SE"]; return dirs[Math.round(((a + Math.PI) / (Math.PI * 2)) * 8) % 8] + (b.y > 1 ? " up" : b.y < -1 ? " down" : ""); };
  msg(p, "§bX-ray: " + [...found.keys()].sort((a, b) => best[a].d - best[b].d).slice(0, 4).map((k) => `${k} x${found.get(k)} (${Math.round(best[k].d)}m ${arrow(best[k])})`).join("  "));
  for (const k of Object.keys(best)) { try { p.dimension.spawnParticle("minecraft:villager_happy", { x: Math.floor(c.x) + best[k].x + 0.5, y: Math.floor(c.y) + best[k].y + 0.5, z: Math.floor(c.z) + best[k].z + 0.5 }); } catch (e) { /* ignore */ } }
}
function veinBreak(ev) {
  try {
    const p = ev.player;
    if (!p || !flag(p, "vein") || !p.isSneaking || !specialAccess(p)) return;
    const id = ev.brokenBlockPermutation.type.id;
    const isOre = ORES.test(id), isLog = LOGS.test(id);
    if (!isOre && !isLog) return;
    const dim = p.dimension;
    const seen = new Set();
    const q = [ev.block.location];
    const key = (l) => l.x + "," + l.y + "," + l.z;
    seen.add(key(ev.block.location));
    let n = 0;
    const max = isLog ? 160 : 64;
    const deepslate = id.replace("deepslate_", ""), plain = id.startsWith("minecraft:deepslate_") ? id.replace("deepslate_", "") : id;
    void deepslate; void plain;
    const same = (t) => (isOre ? (t === id || t.replace("deepslate_", "") === id.replace("deepslate_", "")) : (LOGS.test(t) || /leaves$/.test(t) && false));
    while (q.length && n < max) {
      const l = q.shift();
      for (let dx = -1; dx <= 1; dx++) for (let dy = -1; dy <= 1; dy++) for (let dz = -1; dz <= 1; dz++) {
        if (!dx && !dy && !dz) continue;
        const nl = { x: l.x + dx, y: l.y + dy, z: l.z + dz };
        const k = key(nl);
        if (seen.has(k)) continue;
        seen.add(k);
        let b;
        try { b = dim.getBlock(nl); } catch (e) { continue; }
        if (!b || !same(b.typeId)) continue;
        try { dim.runCommand(`setblock ${nl.x} ${nl.y} ${nl.z} air destroy`); } catch (e) { continue; }
        n++;
        q.push(nl);
        if (n >= max) break;
      }
    }
    if (n) msg(p, "§a[Terminal] " + (isLog ? "Tree felled" : "Vein mined") + ": " + (n + 1) + " blocks");
  } catch (e) { /* ignore */ }
}

// ---------------- events + loops ----------------
let started = false;
export function startSpecial() {
  if (started) return;
  started = true;
  const sub = (ev, fn, name) => { try { if (ev) ev.subscribe(fn); else console.warn("[Terminal] " + name + " not available"); } catch (e) { console.warn("[Terminal] " + name + ": " + e); } };
  try { system.runInterval(follow, 1); } catch (e) { /* ignore */ }
  try { system.runInterval(record, 20); } catch (e) { /* ignore */ }
  try { system.runInterval(toggled, 5); } catch (e) { /* ignore */ }
  sub(world.afterEvents.entityHurt, hurt, "entityHurt");
  sub(world.afterEvents.playerBreakBlock, veinBreak, "playerBreakBlock");
  sub(world.afterEvents.entityDie, (ev) => { try { const e = ev.deadEntity; if (e && e.typeId === "minecraft:player" && XF.has(e.name)) untransform(e, true); } catch (x) { /* ignore */ } }, "entityDie");
  sub(world.afterEvents.playerLeave, (ev) => { const x = XF.get(ev.playerName); if (x) { try { x.puppet.remove(); } catch (e) { /* ignore */ } XF.delete(ev.playerName); } }, "playerLeave");
  sub(world.afterEvents.playerSpawn, (ev) => {
    try {
      const p = ev.player;
      if (ev.initialSpawn && p.hasTag("term_xf") && !XF.has(p.name)) untransform(p, true); // a transform never survives a relog
      for (const e of p.dimension.getEntities({ tags: [PTAG], location: p.location, maxDistance: 100 })) { const o = e.getTags().find((t) => t.startsWith("term_owner_")); if (o && !XF.has(o.slice(11))) e.remove(); }
    } catch (e) { /* ignore */ }
  }, "playerSpawn");
  const use = (ev) => {
    try {
      const p = ev.source, it = ev.itemStack;
      if (!p || !it || !specialAccess(p)) return;
      if (isAbility(it)) { abilityUse(p); return; }
      const g = gadgetOf(it);
      if (g && GADGETS[g]) gadgetUse(p, g);
    } catch (e) { /* ignore */ }
  };
  sub(world.afterEvents.itemUse, use, "itemUse");
}
export const isTransformed = (p) => XF.has(p.name);

// ---------------- menu ----------------
const onoff = (v) => (v ? "§aON" : "§foff");
const tgl = (k, label, note) => P((p) => `${label}  [${onoff(flag(p, k))}§f]`, (c) => { const v = !flag(c.player, k); setFlag(c.player, k, v); msg(c.player, (v ? "§a" : "§e") + label.replace(/§./g, "") + (v ? " on" : " off")); }, { stay: true, noRemember: true, noTarget: true, key: "sf_" + k, ...(note ? {} : {}) });
export function specialMenu() {
  return M("§dSpecial Features  §7(transform, gadgets, tricks)", [
    T("§dTransform into a mob", [
      dd("mob", "Mob", [...MOBS.map((m) => [m.replace(/_/g, " "), m])]),
      txt("custom", "...or type any mob id (overrides the list)", "", { ph: "zombie_villager" }),
    ], null, { noRemember: true, noTarget: true, run: (v, c) => { transform(c.player, v.custom || v.mob); } }),
    P("§dBecome myself again", (c) => { untransform(c.player); }, { noRemember: true, noTarget: true, key: "sf_untransform" }),
    P("§dGet a new Ability stick (while transformed)", (c) => { const x = XF.get(c.player.name); if (!x) { chat(c.player, "§e[Terminal] Transform first"); return; } try { const s = new mc.ItemStack("minecraft:stick", 1); s.nameTag = "§bAbility: " + ability(x.id); s.setLore([ABILITY_LORE]); inventoryOf(c.player).addItem(s); } catch (e) { /* ignore */ } }, { noRemember: true, noTarget: true }),
    ...Object.keys(GADGETS).map((k) => P("Get: " + GADGETS[k].name + "  §7" + GADGETS[k].info.replace(/^Right-click: /, ""), (c) => giveGadget(c.player, k), { noRemember: true, noTarget: true, key: "sf_give_" + k })),
    tgl("magnet", "Item magnet (pulls drops to you)"),
    tgl("vein", "Vein miner + tree feller (sneak while mining ore or logs)"),
    tgl("xray", "Ore X-ray (shows nearby ore in the action bar)"),
    tgl("moon", "Moon gravity (high jumps, slow fall)"),
  ], {
    title: "Special Features",
    body: (p) => (XF.has(p.name) ? "You are transformed. Use the Ability stick for your mob's move. Sneak in the air to hover if you are a flyer.\n\n" : "") + "Gadgets are normal items renamed; right-click to use. A transform ends when you die, relog or choose 'Become myself again'.",
  });
}
export const accessNode = () => accessMenu();
void norm; void num; void heldItem;
"""
FILES['scripts/structdata.js'] = r"""// generated by tools/mkstruct.py
export const STRUCT_META = {"shared_house":{"size":[64,35,64],"edges":{"n":[24,24,24,24,23,23,23,23,23,23,23,23,23,23,23,23,24,24,24,24,24,24,23,23,22,22,22,22,22,21,21,21,21,21,21,22,22,22,22,22,22,23,23,23,23,23,23,23,23,23,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"s":[19,19,19,19,19,19,19,19,19,19,19,20,21,21,21,22,22,22,22,22,22,22,22,21,21,21,21,20,20,20,20,19,19,19,19,19,20,20,20,21,21,21,22,22,22,22,22,23,23,23,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"w":[24,24,24,24,23,23,23,23,23,22,22,22,22,22,22,22,21,21,20,19,19,19,19,19,19,19,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,19,19,19],"e":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]},"groundMedian":19,"shaft":{"x":14,"z":37,"w":4,"y0":0}},"orion_house":{"size":[64,35,64],"edges":{"n":[19,19,19,19,19,19,19,19,19,19,19,20,21,21,21,22,22,22,22,22,22,22,22,22,21,21,21,21,20,20,20,19,19,19,19,20,20,20,20,21,21,21,22,22,22,22,22,23,23,23,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"s":[12,13,12,11,9,3,4,5,5,5,7,8,9,10,10,11,11,11,14,15,17,17,18,18,18,18,18,19,19,19,21,23,24,25,25,25,25,24,23,22,19,18,13,13,13,10,8,6,2,0,2,3,3,3,4,4,5,5,5,6,6,6,6,6],"w":[19,19,20,20,21,21,22,22,22,23,23,23,24,24,24,24,24,24,24,24,25,25,25,25,25,25,25,25,25,25,25,26,26,26,26,26,26,26,26,26,27,26,26,26,25,24,24,24,23,23,23,22,22,22,21,20,19,19,18,18,18,16,15,12],"e":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,2,2,2,3,3,3,3,3,4,5,5,6,6]},"groundMedian":18}};
"""
FILES['scripts/structs.js'] = r"""// Terminal - house structures: places the Shared House / Orion's House so that the structure's own terrain meets the
// world's terrain (Y chosen to match, then a smooth skirt of terraforming around it), builds an island in the ocean,
// and continues the obsidian "button fall" shaft down to bedrock with dripstone at the bottom.
import { world, system, say, notify, bar, short } from "./lib.js";
import { M, P, T, num, txt, tog } from "./forms.js";
import { STRUCT_META } from "./structdata.js";

const HOUSES = {
  shared_house: { label: "Shared House", id: "terminal:shared_house" },
  orion_house: { label: "Orion's House", id: "terminal:orion_house" },
};
const SEA = 63; // sea level: water surface block is y=62
const BUDGET_MS = 22; // per tick

const SOFT = /(leaves|_log$|_wood$|^minecraft:log|vine|snow_layer|sapling|flower|petals|azalea|mushroom|bamboo|cactus|sugar_cane|kelp|seagrass|lily|bush|dead_|torch|fire$|web|moss_carpet|wildflower|dandelion|poppy|tulip|orchid|allium|daisy|cornflower|rose|peony|lilac|sunflower|pitcher|roots|hanging|stem|berries|dripleaf|^minecraft:(short_grass|tall_grass|fern|large_fern|tallgrass|double_plant|red_flower|yellow_flower|carpet|pale_moss_carpet|leaf_litter))/;
const LIQ = /^minecraft:(water|flowing_water|ice|packed_ice|blue_ice)$/;
const TOP_OK = new Set(["minecraft:grass_block", "minecraft:sand", "minecraft:red_sand", "minecraft:gravel", "minecraft:snow", "minecraft:mycelium", "minecraft:podzol", "minecraft:dirt", "minecraft:mud", "minecraft:coarse_dirt"]);

let current = null; // the running job, so only one placement runs at a time
export function stopPlacement() { if (current !== null) { try { system.clearRun(current); } catch (e) { /* ignore */ } current = null; return true; } return false; }

function runJob(gen, done) {
  current = system.runInterval(() => {
    const t0 = Date.now();
    try {
      while (Date.now() - t0 < BUDGET_MS) {
        const r = gen.next();
        if (r.done) { stopPlacement(); done(); return; }
        if (r.value === "wait") break;
      }
    } catch (e) { stopPlacement(); done(e); }
  }, 1);
}
const cmd = (dim, c) => { try { dim.runCommand(c); return true; } catch (e) { return false; } };
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const smooth = (t) => { t = clamp(t, 0, 1); return t * t * (3 - 2 * t); };

// natural ground below trees/plants; water => seabed
function nat(dim, x, z) {
  let b;
  try { b = dim.getTopmostBlock({ x, z }); } catch (e) { return null; }
  if (!b) return null;
  const top = b.location.y;
  let water = false;
  for (let i = 0; i < 80; i++) {
    const id = b.typeId;
    if (LIQ.test(id)) { water = true; } else if (!SOFT.test(id)) break;
    const nb = b.below();
    if (!nb) break;
    b = nb;
  }
  return { top, ground: b.location.y, water, surf: b.typeId };
}

function* place(p, key, o, report) {
  const dim = p.dimension;
  const meta = STRUCT_META[key];
  const [X, Y, Z] = meta.size;
  const R = Math.max(4, Math.min(48, Math.round(o.blend)));
  // --- where ---
  let cx = Math.floor(p.location.x), cz = Math.floor(p.location.z);
  if (o.at && o.at.trim()) {
    const t = o.at.trim().split(/[\s,]+/).map(Number);
    if (t.length >= 2 && t.every((n) => isFinite(n))) { cx = Math.floor(t[0]); cz = Math.floor(t[t.length - 1]); }
  }
  const ox = cx - Math.floor(X / 2), oz = cz - Math.floor(Z / 2);
  // --- load the chunks ---
  cmd(dim, "tickingarea remove term_place");
  const x1 = ox - R - 2, z1 = oz - R - 2, x2 = ox + X + R + 2, z2 = oz + Z + R + 2;
  if (!cmd(dim, `tickingarea add ${x1} 0 ${z1} ${x2} 0 ${z2} term_place`)) cmd(dim, `tickingarea add circle ${cx} 64 ${cz} 4 term_place`);
  let tries = 0;
  for (;;) {
    let ok = true;
    for (const [x, z] of [[x1, z1], [x2, z1], [x1, z2], [x2, z2], [cx, cz]]) { try { if (!dim.getBlock({ x, y: 64, z })) ok = false; } catch (e) { ok = false; } }
    if (ok) break;
    if (++tries > 400) throw new Error("the area would not load (try standing still and retry)");
    report("Loading terrain...");
    yield "wait";
  }
  // --- choose the Y so the structure's ground meets the world's ground ---
  const ring = [];
  let waterN = 0;
  for (let i = 0; i < X; i += 4) for (const z of [oz, oz + Z - 1]) { const n = nat(dim, ox + i, z); if (n) ring.push(n); }
  for (let i = 0; i < Z; i += 4) for (const x of [ox, ox + X - 1]) { const n = nat(dim, x, oz + i); if (n) ring.push(n); }
  if (!ring.length) throw new Error("could not read the terrain here");
  for (const n of ring) if (n.water) waterN++;
  const island = waterN > ring.length / 2;
  let H;
  if (island) H = o.island ? SEA + 1 : null;
  else { const hs = ring.map((n) => n.ground).sort((a, b) => a - b); H = hs[Math.floor(hs.length / 2)]; }
  if (H === null) throw new Error("this spot is ocean and 'build an island' is off");
  let oy = H - meta.groundMedian;
  oy = clamp(oy, -60, 319 - Y);
  yield;
  // --- under the footprint: fill any gap below the structure (valleys / seabed) ---
  let cnt = 0, total = X * Z;
  for (let x = ox; x < ox + X; x++) {
    for (let z = oz; z < oz + Z; z++) {
      const n = nat(dim, x, z);
      if (n && n.ground < oy - 1) cmd(dim, `fill ${x} ${n.ground + 1} ${z} ${x} ${oy - 1} ${z} minecraft:stone`);
      if ((++cnt % 150) === 0) { report(`Preparing ground ${Math.round((cnt / total) * 100)}%`); yield; }
    }
  }
  // --- the structure itself ---
  const ents = o.animals !== false;
  const head = `structure load ${HOUSES[key].id} ${ox} ${oy} ${oz} 0_degrees none`;
  if (!(cmd(dim, `${head} ${ents} true false 100`) || cmd(dim, `${head} block_by_block 0 ${ents} true false 100`) || cmd(dim, `structure load ${HOUSES[key].id} ${ox} ${oy} ${oz}`))) {
    throw new Error("structure load failed: is the pack's structure file present? (terminal:" + key + ")");
  }
  report("House placed, blending terrain...");
  yield "wait";
  // --- terraform: clear overhangs above the house, blend a skirt around it ---
  const pass = [];
  for (let x = ox - R; x < ox + X + R; x++) for (let z = oz - R; z < oz + Z + R; z++) pass.push([x, z]);
  cnt = 0;
  for (const [x, z] of pass) {
    const dx = Math.max(ox - x, 0, x - (ox + X - 1)), dz = Math.max(oz - z, 0, z - (oz + Z - 1));
    const d = Math.sqrt(dx * dx + dz * dz);
    if (d > R) continue;
    const n = nat(dim, x, z);
    if (!n) continue;
    if (d === 0) {
      // inside the footprint: remove any hill or tree that sticks out above the structure's roof
      if (n.top > oy + Y - 1) cmd(dim, `fill ${x} ${oy + Y} ${z} ${x} ${n.top} ${z} minecraft:air`);
    } else {
      const lx = clamp(x - ox, 0, X - 1), lz = clamp(z - oz, 0, Z - 1);
      let side, idx;
      if (x < ox && dx >= dz) { side = "w"; idx = lz; } else if (x >= ox + X && dx >= dz) { side = "e"; idx = lz; } else if (z < oz) { side = "n"; idx = lx; } else { side = "s"; idx = lx; }
      const he = oy + meta.edges[side][idx];
      const hw = n.ground;
      const s = smooth(1 - (d - 1) / Math.max(1, R - 1));
      const target = Math.round(hw + (he - hw) * s);
      if (target > hw) {
        const beach = n.water && target <= SEA + 1;
        const top = beach ? "minecraft:sand" : (TOP_OK.has(n.surf) && !n.water ? n.surf : "minecraft:grass_block");
        const body = top.includes("sand") ? "minecraft:sand" : "minecraft:dirt";
        if (n.top > hw && !n.water) cmd(dim, `fill ${x} ${hw + 1} ${z} ${x} ${n.top} ${z} minecraft:air`);
        if (target - 1 >= hw + 1) cmd(dim, `fill ${x} ${hw + 1} ${z} ${x} ${target - 1} ${z} ${body}`);
        cmd(dim, `setblock ${x} ${target} ${z} ${top}`);
      } else if (target < hw && !n.water) {
        cmd(dim, `fill ${x} ${target + 1} ${z} ${x} ${n.top} ${z} minecraft:air`);
        cmd(dim, `setblock ${x} ${target} ${z} ${TOP_OK.has(n.surf) ? n.surf : "minecraft:grass_block"}`);
      } else if (n.top > hw && !n.water) {
        cmd(dim, `fill ${x} ${hw + 1} ${z} ${x} ${n.top} ${z} minecraft:air`); // keep height, drop floating foliage
      }
    }
    if ((++cnt % 90) === 0) { report(`Terraforming ${Math.round((cnt / pass.length) * 100)}%`); yield; }
  }
  // --- the obsidian fall: same 4x4 ring with the 2x2 button core, all the way to bedrock ---
  if (meta.shaft && o.shaft !== false) {
    const sx = ox + meta.shaft.x, sz = oz + meta.shaft.z, w = meta.shaft.w;
    const bottom = -59; // lowest ring layer (the bedrock band is -64..-60)
    let n = 0;
    for (let y = oy - 1; y >= bottom + 1; y--) {
      cmd(dim, `clone ${sx} ${oy} ${sz} ${sx + w - 1} ${oy} ${sz + w - 1} ${sx} ${y} ${sz}`);
      if ((++n % 25) === 0) { report("Extending the obsidian fall..."); yield; }
    }
    cmd(dim, `fill ${sx} ${bottom} ${sz} ${sx + w - 1} ${bottom} ${sz + w - 1} minecraft:dripstone_block`);
    for (const [ix, iz] of [[1, 1], [2, 1], [1, 2], [2, 2]]) {
      const tip = `["hanging"=false,"dripstone_thickness"="tip"]`;
      cmd(dim, `setblock ${sx + ix} ${bottom + 1} ${sz + iz} minecraft:pointed_dripstone ${tip}`);
    }
  }
  cmd(dim, "tickingarea remove term_place");
  // put the player just outside the west edge, on the ground
  try { p.teleport({ x: ox - 3, y: oy + meta.edges.w[Math.floor(Z / 2)] + 2, z: oz + Math.floor(Z / 2) }); } catch (e) { /* ignore */ }
  return { ox, oy, oz, island, shaft: !!(meta.shaft && o.shaft !== false) };
}

export function placeHouse(p, key, o) {
  if (current !== null) { say(p, "§e[Terminal] A house is already being placed. Wait for it, or stop it first."); return; }
  if (short(p.dimension.id) !== "overworld") { say(p, "§e[Terminal] Houses can only be placed in the Overworld."); return; }
  const rep = (m) => bar(p, "§b" + m);
  const g = place(p, key, o, rep);
  let res;
  const wrapped = (function* () { res = yield* g; })();
  runJob(wrapped, (err) => {
    if (err) { cmd(p.dimension, "tickingarea remove term_place"); say(p, "§c[Terminal] House placement failed: " + (err.message || err)); return; }
    notify(p, `§a[Terminal] ${HOUSES[key].label} placed at ${res.ox}, ${res.oy}, ${res.oz}${res.island ? " (island)" : ""}${res.shaft ? ", obsidian fall continued to bedrock" : ""}`);
  });
}

export function structuresMenu() {
  const mk = (key) => T(`Place ${HOUSES[key].label}`, [
    txt("at", "Center on x z (empty = where I stand)", "", { ph: "100 -250" }),
    num("blend", "Terraform skirt width (blocks)", 20, { min: 4, max: 48 }),
    tog("animals", "Include the animals", true),
    tog("island", "Build an island if this spot is ocean", true),
    ...(STRUCT_META[key].shaft ? [tog("shaft", "Continue the obsidian fall down to bedrock", true)] : []),
  ], null, {
    noRemember: true, noTarget: true,
    confirm: () => "Place the " + HOUSES[key].label + " here? It overwrites a 64x64 area and reshapes the terrain around it. There is no undo.",
    run: (v, c) => { placeHouse(c.player, key, v); },
  });
  return M("§6Houses  §f(Shared House, Orion's House)", [
    mk("shared_house"),
    mk("orion_house"),
    P("Stop the placement in progress", (c) => { notify(c.player, stopPlacement() ? "§e[Terminal] Placement stopped (what was built stays)" : "§e[Terminal] Nothing is being placed"); }, { noRemember: true, noTarget: true }),
  ], { title: "Houses", body: "Each house is a 64x35x64 chunk of terrain with the build in it. The Y level is chosen so its ground matches yours, then the terrain around it is smoothed to meet it. In the ocean it becomes an island." });
}
"""
BINARY['structures/terminal/orion_house.mcstructure'] = """
eNrsvdmTJEee3+d51NGF7uqj+gYaaEzPzM7sAJi+u7G7s4trsAPuzA52Ae5SXJGlrMrsqtzOqqzJzOpGQ+JySVGiKIkiRUnUkpKG
h15kphc90PSiFz7rD6BRMlEmmcn0Kv4FhNwjsyo9IuPw8IjIuD4fm9+gK6vS3X8eER5+fP3nG0K0NsWz4eigM9l+0RuN+8PDhhDi
TFuM+1/3Wi357w+k3Zn9d+OMGE9Gx7uT41HvzDmxMxjuPt/uH3b7u73xa035B+Ku8/+VoSHqQVMAQB7PUWtm+F9uWjVvR6t0H+M/
/tvWAde/vr63M0p/pST+r1aoH9O08H+tBv63AqxdIf+Fpe9rFW4HWyG25uN/FeqhFXHN255rv6Z9VvZ6iPJ7LcDWpZ0JqYdWwftj
Udd8NcR3Pwurh1YO/jd92veWgbVj+q3bhud5CauDVob96aaP/zbPuK29Nrt/2gb3hY0Jz3/9rBnD57MW9/ua5fMRZK0lmPc6n83Y
Z+89of98Lmb9JK2r9hJ9TWKb0s4nvJfaGT3XRbILnp9XfepobQnPNYZhGIbVyaCcc51N6gAAHRn+s/6L//iP/+hfuP611bE2Lfxv
18z/Vs76l2aB1sfbNfd/WfqXlQLqItoV1b+Y+N2OoXco2/soybrpMuvBRBcQp/1oxdC7Bdmqz5psVnUR1/+4OpC01stt1+nTvP+T
6H/aGWg+wvLLQv+SRBeStl0M0Sms5aiB8fqct1YgS/1Ly6OJKKouYtXgWrQtrQ5akFXDzzAMwzAMq4f+Bf0H/qN/AfQf+M/65yKX
NMN/1v/xH/0L1x/9h9f/NeK/LHXM0SyQBqRdM/+j9C9VbgtN9S9ZvRP1676lWZ73vcnadlZsLUFn0jLwPQ8NTCsD/YtIWQeSZT2k
7b/pevlqSroPkYIGJqluZlnxMlZT0AKZamCy0oekvSaftbYjDR1M3nFCzi4hBkzRND9Za4W8Pq9WVA+yrv37MuuTGIZhGIb+hbVb
9B/4DwCsfwtb7Ufa698m+VXdf+5//Ef/US7/1ypyf2ShfymTLiCO/y1D/Yv3DII04m4WYdwSR//SCok/UHb9j67/yPJZbwbU31YB
rv1axlqHoPumLPqXVgZtU17n6hRB/5JF3JCw9P30jmnE+yii/1npQOKs05v0G9LwPY8zY/LQdqRlZYtvUiYtzGpCrVDafqp8r9RE
/1KF2CgmOh7ivmAYhmFYMfQvec9l5T2PmKf/6D8AgPXf4vh/qcb+X6q5/6KkGtJ2jc+OrFL8C/yPP26okv4jbf1P3meBLEv7Fcf/
NDQgRdK/rMW8/6vgfyvE/9YSYp8Uxf8o/UsrY/1LEZ77oPW3NOvB5OyWPH2Po3eIM+cWpG9atvanZal/MdF9RPkvcvQ/TR2E6Tq9
ad8hr5g67ZTX6cukf2nnrFvI0+/2kmN2eO3qEuonTCdytaBn+aRxDlKVz0O6llLdYhiGYRiWvv6lmcPe7rT0L62S+Z+2/qdV8xg8
dV//b9fc/zX8x3/8r63+h+svaqv/qJv/zZrrX7zXPo7+Q4hqnoeyVkPtS5T+pQ7anyj9S9bxQIqs/6jyvhW/dfBl6F+K+NzHWdeu
wvxIXP1LO0IDKCz0L3nrf9LQfjSFvf5lWf6nHQfErx6CdJKm8WHEkuMLEQMm/7gdVdL/+Nl1aTeEO67HFTHXKGRdN0U8CypKq3Ez
JQ2M7ufFkupC1hPUJzoYDMMwDFvO+UfNnM42KOqcel31H030L/gv0P8I1r/xH/9L5X9jZvjP+TeC+Ce1v/5V136g/wjXf+B/tr7X
Wf9SBP/bS9S/FLXNX5b+RZRY/5JVDKyi6L6i1hT97glb/1sl8j/sHJeo5yLu+UjLPAOqncK6fVljwGSlgSiL/qVMZ/1UWf+Sla6q
jH7a2lXPmUnqv5szYz0TwzAMw7LXvwBnEZU9Hnad7x30PwL9j0D/gf6jnhoIr/+NGq7/43897/8661/i6D+qvg5cx9gvdfXfbz3M
r0/YLpD/WxmvA79ecHsD/Uum+o866V/WEp5/VJU23zbWR1n9TqKBuBnj2UhLr5CF/iWrtfm66V/Uevu5kpyDlLcuQtXVGR8dWVb1
VBY9iDdWyWZKGpiqx0BZ9cQWUraB/gXDMAzD0L8EcEtUUz9zydD3WwWsg6R7iS4l9L9V8/sf/Ut1z/YS6F8E+hf0H3H1Hw38R/9T
Y/2HKSs10H8I9B+VXwcvg/9bGa4Dl+H+31qy/qNIvJGxBgD9S/T6o6iZ/qNdQf/bKehfkmoz8tS/ZH3uT5E1MGlqAdol1MFUIbZJ
0fUvVw30F8vSCel+ny/hmlRa5yBVzS5qOpeNma1xBhKGYRiGlVL/0lzC2n8R9R/LOkPpVgU1MJeEnf7lVkX0H3HOAouj/yn7mV5J
5qSaNfO/XfNYVpz/gf6hEWL4X339Rxp+r1RE/1GX595E/1GHe79u+p+y6j+yXAeuy/0fR/8hKqp/addU/xK2DlwX/Uu7pvqXEx9W
a6Z/SVP/kdbavMhJ/7LMtfm6nH0UtOZeNP1LXusqN7V/n1uy/qVVEh3IZsD5PW2BBibsedN1LxusYWIYhmFYofQvtwJMLHnd9VaF
Y6DYXANRwDoQNfZfLPk5FDWMexIV/6Zu2pco/Q/nX4na6J/qfP4L+pd66l/083/S8HfFMM+qxH+xrfMi61/q8E4I0r/UMfbNsvwv
Sr8qSv+S9v3fLFC/Okz/UuTxfZX0L3ndA1H6l1bFdUBR66FRa7Ci4PvGmimffZRE/9Ja0lgzyv8i61+EyE7/InLWv7RrpH+5UPAY
OXnpIK6lENekivoXUw3iGfQvgXohr+6FmC8YhmEYVgz9yy1DE571h0ZF9A9xfBcF0SCJmmg/8F+g/ynY/Gze+o9mDX33819w/let
fA86/6tRI/3PMv23md9+Owf/s/Y9Th28XTH9S1H8zyP+TRHWFE3i34iax78RFda/tMTy9r9koX95M6Hv7Zz8t70PvPqXt4RdPMMT
/y/mGP8mjXshif9x9D9F1QC95XM22FYC/UvZ4t+85bmHovy30UC0M9C/pDXeesvwOSqi/iWN84/eWnLsmxM7WxD9y1sx/z4PDUOa
dfN2hP/f8lgRNCDXcz4D6SSN1RJoYDYzOAOpqmt1lz0/b4jFc5DusKaJYRiGYUvVv9yKaWIJe46XrX+Iq/3Jev99HvqPomh/0L/g
v6iA701R/jPYiug/+p/6ar/Q/wTrf0TM8/XKtP5vqn9J2/8i7S1vlUj/U5X4N2XQv9Sp3Suj/9+W9h1p3y2J/iVNlN+/ksJ9387Z
f1v9y9qsDr4n7fvSfjXGfRC2HlrEmB1ZtXlF0r8k9X/NUP8StRbcKnn8GxP/2ymeZ1O2OHethJqGrLQdImDNvp2C7z/QypqH/sWm
nkyfyTdC6q2tpfVORvoX0zNX4taNqf/ven5+T9oPNWt5ylDEWCfLiP3SLvgZPmspaISqrn9Z1cz7uzs+n6N9wTAMw7Dl6V9uWZqo
kP7FxneRcfybPHQoZYh9s2wNkCiY/qVOa91V8D+N8pY59s0yytascfwf/Be1XAdu5ax/adVY/5P3GlNL5Kv/yNP/ouhfWgL9C/7H
525N9T9e7mVw/lPR8MZ/uS/M4p2YxsGoan9+WfoXW01P2v4/0CyOBiSp/qUo55s9lPZI2uMc9S959mmUL0+0djGtGCB5nGGTRl2k
5f/qkuJ3eL/7VLumJ3m/PzP1718L0L9402mXRP/y69J+Q0w1nernH83S+U1Pur81++8Hs7/7UNpHmn1nZh8XWAthcu98EnG/fFJi
/UvUPYT+RYjXxKKmRf37nAiPm4NhGIZhWL31L8vSP9j6XhX/hbDX/oic9C9ZztcUJd5KmN91Weuugv9Jy+qtgyRzTSbxtos+Xx7k
v0k+WxV/XsreJlyquf6l6P63ChILo5XSXlP0L/hftvs/L/2PQP8i0lrr/LG0T5ekf2kWtA7WaqB/ed1j91OM/bNW47hPVdN/ZKV/
aZVI//Lbwl//0kq41mpSH2n2aWzS0J/nnxjG/qmqBqaV4OyrNPQLaehfTMrhV0/tgpwBFLduPpP252b/jeN/WJtWVv1LOyJOUNnj
v6RVR3U7/8hPj7fKGmYl7ZOU/65s9jvSfmpgP+NewTBM5KN/SVP7Uhf9izDUvzQr6L8fQde+WRH9ixDFOvuoLvqXZkb+b6F/qaT+
RXD+j6iTBgT/ixGfvW73f5FioNTZ/7Uc9Txl17+U+cyMVgr6jzL7Hkf/UqWxgs35T1Xzvcj6n2bGZ522Q+a/itCeZeV/lvoXUWCN
oF97H7ZWHmctOkl/piXMtBu2/CSGDsBkzbidgwYmzX5ZXjE8kpjK43c9ZvPsFk3/ElTOn2vm579N29Uusa6jyucfmdZTXN1Y1fQv
n0v7vRD7XLjPSara2qTy7/cN/K+q1dn/Lwzv/y8rXAd/XoRrf/4A/QKG5aJ/uSWSaV9ERfQvaWpfGhmdeWJSliTx/rOK+1IW/23O
m8lL+1G083+2Mp5LDPO/VdP4L0nPKd+qwLw4+hf8F1x/9C8F0YDkQTtHX8quf0m6hlPm+DfLOsegKPofb/+j7L63UtK/lG2tvJVz
/JsVw79ZWaIGBP1LeJ+gVSH/66Z/2bLQ/8RZixYJ3v1Z9k1/ot3bcePfpKFlKJr+pV2QGCc2+pc1A+1WFfQvWfhfd/3LagX0L2Hr
31XXvygf/1DaX5D2b83sL87s5Pd/NPv3WWmXK7Y2qfz7tzWfT+rgL2m//8sVXps98X97Zv+OtM7svztiqo35I1Fd/cvvzf69O/O5
O7Oe5v+XFdcAfRIS9+fLGugTfgftDyaqoX8RS4x9ElVOkbP2RRhoX/LQf2ShgREFi3+Shf9FnEdsFlz/klUskbL4H0dL0sxAj9Wq
+bk86D9AoH/B/wKsyYqa6V/y9j9v/UtRYqDYvH/rqn9p1lD/ItC/pMpKTvlt1Vj/shVD/xJ0hkoe/n9b2nekPUthbJlE/7LM51r5
vDfz++T6rM1+9rN97d8n3+sn0L+0LGLABOli4vZ5/tinfL8u7XmCuV2b85/yigETdq6PMIjzE/RuapckBozu/1Mx1X8MpB1EnP9T
VA1Ikvo40b88FdHnH5VF/9Jekv6lVQEdSBL9S7tC+oeo3/9RxfUfUb//yzX1/1DUR/8S5n/V9S9hv6+D/kXVwVDakWa/qInvQRog
tD/l078IC/2HqEj8F1Fh/4tM0f3PI/ZJ0fzfyngesa73fhHP4yrb2gEAAAj0TxU6A8dmXTduDJSynAOUtv9lOwenbs+7jf6nCmwF
nI0gahb/ZSTc++Lr5H+S+C956IHSmluwPf/Jdi06zdiHP4n4/ThAp7rlyWfVYk0+aSwPEbPexhb9MlW+d5YQ/+XM7L/nM4z/otL8
bsz4J2sF1YC0U9K/rJVU/3InR/1Lu+b6lzroHyY++pfVGuk/TuJ/VFX/8kmE/8c1178co3+pjf7lheezlzXTv6g6+ErUU/vj1QD9
TBRD/yJC1lhNyercI/Qf+F9n/Qv+Lyf+E/oXgQYGoKI6QgBRoHhd+C9y1f80K6iFqKP/LQv9j6ig72s1932tRu1mqwTxb0QO5z+Z
6BSKdGZj3LmFlkf7ZHOGSlyNR5rv3w+lvZL2dUwN1VaA3i/umryt/kUI+3OPWgmfn7g6CJN141UfXUMW+oXPPPoP3fzuXRUz6OOc
NCCbM0sz9stagP9l07+sJtC+oH8R4t8V4dqXMP3LqkenVlb796T9lYDf/YmofvyXvyqi43/UNf7Ln1b8+n9h6D/6F/QvdaqDlzXV
v6g6+GsZ+J4nWWpfBOvf6F9q7j/6D/wPO/8IQFRIAyLQv0CB9m+ndY5lGc9drJvv6H9AVFz/U7UYMK0a+36yVlQ3//U1srWaPLv6
NV9NEP+lKM9OWP5hcbqSnP9UFm1Q0Dl97RTOZLHRv4iY91da/qehg7g+++9l7blZzVj/IiL0St57t53jOTh3RPpnH8X1/ycFjv9y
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
w7BqmbjbFN8AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAQOG4LYTAf/zHf/zHf/zHfwAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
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
3M4oC/1ydGX6vYH8gziXY9TrOj1pOUWoNd/r58TpL1RLIb8n/7m+Of/Uedqa4vhIjn5PPxz39w7V5J18hrQ/dZrpthjLIYKernqK
pulmXcxp3sUqqJNJwoI6zsYp6OtaQWWGB/KWmyU46OzMC6v780IN+3flH+53Bs9ask05MmhLuqPINkotCzXOCTmrtbfXkx6ENVP6
qs3x4ZFquuUX5BN11JFzDcN5PmbvCDlXIuvv6HiyPehPnHwbWyefjI93JqPO7iSsOG/4FmfamvTiFqalLuv0m7Lxkisawqw9SXif
qZvE8D5TD3nGj4OTxbIfBuPXSSP4iqRzK0x7Ywt3Ql75htyBep9/uDPujV7oud3Ufrv4vKu8Gq+Jk8KGPGD53Of+t5C6NVPplLVN
O2X6bNKg86Jj0cvRK1C2sEeq7rb3h0Ot43FWOCvM+9Mr0ZCz1acldaYDjS7Ulicf90Xy5iF/7vbHndHBLNGGayp5eHg4zd65oI3G
Tf9fTlvwoN86F7IRlLDTb/d4Jt9B4+PxUU92nYzvyfhV2rSq0pedwcC5Y6M6+2ml1QpOS28tpYvjSbxGJq0SNov2dixRdzF2Qa96
p9u35QrkRBtfNC6J6SfbR1JDM57d2fY31qDnep+cF84HCy+RdSFXow6dhywgUb15GHaey87r4Z4qkOv28jywQSOv1hU1N6BWsNS3
t93N5JqYJd3IvA5TvvUDRkop3Prq01IM6QpYUP9ebEhBL7p6C84a2/zWirw7k/TnVNHi9+fGcjT5/NX2UX+sPwTxmozsuh0iq25H
I4VuR95d4dD7MK0Ricoozogk03wbZk3u+Gh0vCurbiLXSedzyusXXLfDSC7Pv6amGWTiI0ezeV4OLVSNOpOeJ63+y15/1B263zJp
FmF6afPJe2Pm/qD3LLn3eiOwI/vhUls0eBZn5jPJjGw7uFwXPV2PwXBvXieyEegPBp3Rduer/rghXhksyKk0jmTL/jxyxf66X1th
pCzI/E5q5ngXt3K/i5v5NyMtsxv2j4+f93aGX0XdL7d0DaDUpx9OOtvj/ePBc1kog6+/7lp26smufIwv669gKT/rxfnujcXalrO9
R92hNoe8MGzXRhs+dW3QOqkn2N06GQ2Z3T2GRuvS6Y9OYtuTV0e9kPZRryelW8m3nhoGOU1ds7qLXu7Lpcs4X9YvwCu5R0LqKGN8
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
T6an33gvyGDhwbj/4LHv5MqZTfHh7CwZp1pmI6LAcdNr4iM55ftc+1u5I0bNXXw+kvGI5Etw9sb+3d7LL1TTI1bWhetXK2L6eWNV
/kM1cw3HlTPic6e1+3B0IE9K7o9/NnyhXvjO7P7mzKvdmVc/nHv1cBkLfpuB406Z//vLz//7Wv7LELx58/9VPf97y8//B3r+95ef
//ypenQv5oaT+ZTl98UPe8+eya7C7Q+Obn8m4w6N+zv9gVpTnHay5Ero/UePbk9Gx73lzmCKGa4ZzNvzGcxpqU9nMU9KG7SmcFl8
52io0pV/OXeyJRu3RwVeXDjvaUi/pV/ye5aX/Kq2TihPxtqdqIk9efkLcH2tlwe/E7o8eOpliS71Hf1S37e81Ff8loTLfaVNF4J1
SUWhL/Spbu3Bk8d3LbbKrok/Nz1MSCV+YZb4cKGPIBN/P/l8x/nF+Y70A03HnAYxKEDQTEjIAHuJDgRmGzTr4in2LVd8x07/cJm1
H5G5zYSPHKj3tYB/QYX5zYjpnWkyQdM7IS7ddB2WPFKRscdHHRmNrre3FzRVY5hc74WKZbiQ3MpS5sM+iDMfthpRJD3858FwZ+qS
wVXzKURAUkFTNSEPrTykVN7Y3qLIBngo/2Z4LAu1JVx/s+38RYLn1ZXarMTrESV2H98io5fK+J0yEXc4PPlS1n7Xe2UUgn12ElIM
X8LKMnPnTIz5tttBTdm287kMFzxLdCOijq67Tp+TMxuzZOQCp8UdFpzarDivRRRHj+zRHXX2hs7Ta1MU/5RmxTgbUQxXIE85JttV
gk5PK79+WXh+5ZwO0hbqbR+joCF5zUp7LsY1nKfwQva8k15Dd2qz4mwu3Kers5fbykzH8MX0ALWP/PtK39f6SvfuJu8rnQnvK3VV
4OKd4x35HfnKHKkXcugRooY9oIBkDXtAb3lTeiablqTFi0zUsJ+zkM6+DB+beuG8iRr2YPSVhvGuvM9sCrOQiOHi1GXv97Zf9Pra
spB8lo8Hk/62fBx687eFeqOMY777/HMyXMC6vvDlXflUDV5pUcNl1rLWhwfCtmVwJWvYvVpMYLwv+4561GnZlnR21chSNDbkeVCy
R3h8cKAe/iTFPMnFsMt1dTGB3uFYj+F8Seify7i4nXHczk1QJoa9sbdd/ZNBf0fKxtQpVX7FNTzWMQWnDEoV1HeL+RL5Vf0lci/5
S+R1EXq3qvmO52r4JsPgjyZ6H8D9m2k/d13G1h4Nh9J12SWWis9j2ciJyLOyDW9pd4aG7xu9OZHFmciXlt6vkscc7KpZGXWt1Adn
ZKz7becTFUd8/gXZXssCym7+ofOjZXs2T8/whaQPXMaHfTkjPTItvuXwSMvF8L10xdXfVMci7MkHaBL3IbwotSr7r2SH1XlxBB5l
ZOiGVhCLN9wzuZA3HXIl7YDPUzJ8g+m9BTnTJDUC4135bG+rhJyBhfkR9IZ9Et9cDN9r+lEtMutuJ/WShuZg+FrTBxrD3X3ZNUy3
jCHpG77UrLQ/H8TS/qzHqKTd0SvVziYpSUhyQaN+T4F0eZdsIuQciH6MRoyi+CZkOEug95dlogedpJ1uJ5GgOQHDxu2wp9Yvtl/O
34JnY9SlmoRxn6JiWZenCRmO1l2z0HIQdDzenp4LO+9etoSTmf3ktp5s0Kg9pNM7+746nk8bMbju5aE8D246uHHW0YN+6ZxZ27jp
/8vpeTpBv53OsDWu+f9WnpEdlKdzLo1lT1z3fFZx52Pcnj5JPRsd90+SuhAjqVuuQ7SlNqG77ZPixYir6jrf52goT5i0ud0XU5ll
fylGb+JlT/aOrYvgn9KsGFsxJoInxzuJJ1rC0psV6XKMLoMcJfUTz6+EJjgr1JWIQuld1HRmzMJTnBXraozLl8Y8WVh6syJdi1Gk
NGbHwtKbFel63Fm7NO70yERnhbsRUbjbCzOnadzz0anOincz4WzDD/TZhvuZzDbobWzn644URSdtqaepGE4QuJ4Jp9+g+qr2BQlL
z2LU75xjNehL3Woms60BWRkO/fXZGfnjZF/OiNrf1MGpGQ7hb7ra3G7XqfhZQkkvpTc9w+H8TT+fdgfHrpOc1y+79iKoB0xdWXX0
rGVpvVkZDuffcJ1cOpKncs+vw3E35fKGZ2Y4tNc7iwe9bv/4IMsiR+RmONh/w3X0ZEce3L2kWl7MzHBu4KJ7dns37MhDQy3ILJko
BUBEh/joWE1WPuuf7h+Ls+q/M1IHQB4cy0USuR6UtMVyp2a46n/VfcJvosIEpWU4ReCeae8fjOUL5dnx4d7xOGnNuFOzmCyQEx1q
FGhfmsDEDKcI3gy8zp63newM7R/Llmz+a/lK3rTfdOmXWdDoPKSV0W+HDEocnlXQFEDIBT9NQL67DsKLet5+ssiVS9C0wklaFxbT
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
nh9ZHX89NfSw6YhpYcuTsONPEl/3RGCcLjh2j09jzsYR9p0mkLRtPE3I4iDI01XTQUc7Qs1ycdCVmGG31BVBT4VaUOFJ7c5KC0gq
KvrqhWhNkpLhRs1VXwi/p1Uys+DWenJbljqBI7m1bTJfu7lsu+oykh8knJ12QpHqCV2NUUVXvSefyxZpMjkNSXvNskyzoMt2W+xc
A5bhS9PzGl1zt73Ort1p44uppNTz0zfjPbyfyWa8a7696f1hzz/Sxfz7Mou2ULGJN9ry303lzkXRbInBi0Fr9vMlz8/nZz+vzH6+
Ofu5IYRloGe7vZNShdpTqubd3smdG3OX33vz6/L0bgo98hvm4WB2ZTOtViktBBDXvKE+PWk1YvTPn8m4E/KozuUEI55lZrGzTa42
ykWqzAsbmKXhhjbX+v7B8LmuaUq7rIt5GUpa3cKt8VFHCqtktMl9fRvMFeH+zWwtPcHcsDs9C9HJNfdi+kvnZT6Zh0NcjSE36xy+
0OScqV+ahawMl4xcb3apDum6u6iGk4WWyoB5hoYLSDcXY9s7cVRUk5j0iERveoZrRu4jn4fP1fr4s6Rd/NOEDJeFXHfTfn8s1xe6
24ulaZ0VzofyJpZqjK5z4eyvZHimhgtGW96ut6vAZo+JZ85dvj9PfnRS256cxO2yuxinxTJcXXJLi3ZdwxsrhyxffbO8Lca97k7D
8UDuZju0GPGqXX/Dsb4/rHVZnH4oD7WTAcdsDoHxzcNCAexIzLOb2V/IykL5Oxl1nLCfGRc1MEuL4La9w64TjCXTAgdkaLjU47M0
kXF5g3I03BZnEvwm0/IbFsBid92OHI31IhfcLcX3ixlZTH5ccct7Zc9U7wNGxUi6ExRoSY5GewcqqclxhsMLo+wNgya9E3kTLMen
eOUInBEym08ZLW65fHr3/lJ3LYwnBrsW5vMzm35bX3dOj4hsxHhDZriXZyEbi0NUnJmIDMvon5fhwNynyc+wqEG5GQ7QL3vm0uWq
znNtSNU6J3YH02iuu6oAs7t6emKufYzweU6GW1Fd3VvPyoF2mqRth9m1gLAa4/o6N0c6BQpK1nA8X4D+7XqcE7+mt2o6VRecsOFY
/lv6i2W6KWT+TkmnjCZZGA763YdjHHb153VNTD8ZO0+qnCm37zdNEzIczrsU5PtqOSDlkgVlYDg2v+xevky7dP7JGyo8PVtdZOci
w7rTM7DY7XsS5cV+6i04NcOR/Ovu5kyKFeXAdf+VfYlCEzQcu7vCMkuR7+5+okoKSc5wZO7SSp/GnU7jorlTMxx5X3Sf37vff9HL
5qBgn4yiluAvmEwzyHBYo0hNZeyUrljuFJymNN9xdjXRnmY9gPO1GBdSlsJEGm159WapWyzse+r8ZPuxhUBz0zM3n3CNfrS4E/7p
3QeZrwVvuve8di3WgS96g7qNxxab4G+6XpO78jCbkdogqicXRyLpEkfJuD1SgnDaiWpZKmWOOkfBq5umT+fBkbyMB50j86XHpkk6
q7YqGTnhLjsl84TWfIUaDZl350gJ6NQOr+3pNq+xur7q4/5YypylqF7Gn1E/OkfMyBux95VSYrTXnQ+Pj/vdP24K8W+++eab0CsX
Wrp1/9JFFKPpLsbIpBiude1OtzvoWegv3Xs5Q/rMMznMOTH9q1mYT6WEOfOmUCtzMtVt2bM9cB4J+QaU4WakLkiddLTxgfaEi8Uy
yF9GPNNhX2rYfKlp86WWzZfaNl9asfnSqs2X1my+tG7zpTM2X9qw+dJrNl86a/OlczZf2rT50nmbL12w+dJFmy9dsvnSls2XLtt8
6YrNl67afOmazZeu23zphs2Xbtp86XWbL71h86VbNl960+ZLb9l86bbNl962+dK3bL50x+ZL37b50ndsvvRdmy/9is2Xvmfzpe/b
fOlXbb70A5svvWPzpXdtvvSezZd+aPOluzZfumfzpfs2X3pg86WHNl96ZPOlxzZfemLzpac2X3rf5ku/ZvOlX7f50m/YfOlHNl/6
TZsv/Zb3S8YjUkd/dxyyuuA/kvsk9kiuERUnUJ5P3ZHHXp7OjjC8Y3jH8I7hHcM7hncM7xjeMbxjeMfwjuEdw7uI4d1bAVvWR+PZ
Ce1R/dWIIePLodxvpie0Gb0XPjTxb/kW+DQCup7VecvFyt7gldzzE9ATjlvemy5Ztxr6ytDqcnT8ah684qJlELE9uTt67I4XcSm1
XfzG4TnavucGzU5UdiV22fIAlfHRK8fVqC55I+qsg+PxfkAPPfSqRunQTo57Hw210LTX/A98PzM/8P3MhvixOsJLKVjG0wxXxadO
aMNG0tyv55r7jcS5x5MN/UCXDT1MdytKxCOttZm9wUFguGqf+6u1IX6/J8PYjD6W2zUjm5E3ffN0VOb6saGNtPN9wzffQW9P6byD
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
"""
BINARY['structures/terminal/shared_house.mcstructure'] = """
eNrsnQmcHEd976tmtZo9LMm2ZPkEZK4Qg0CWLFs2BsuyDXawkYjNJQUvI+1IWrS7s8zu6nDIi03CCyEHBBISEpIQk4QchFzk5QXI
izkeL+GKkxByAwk5gQQCJCGEWK96pkdb09PdU91dfU1/v5/PTzuao7v/1dXV3VW//teUEGMbxdFWe6GxMnOy2V6eay1KIcTkOrE8
d19zbEy93qv0OPfv1KRYXmmvHllZbTcnN4jD860jJ2bmFmfnjjSXp2vqC2JH599KIl0RP7B/ihd3kMpGzXL8ckTir4V8JkewHkSJ
P85xMKapiu1hGeJf52pUGFaH/eKP+ptRil/kFH+RyryW436q6t3OqMcuxehc36alqsadZVnIEiqr2McLJJvxm8a43lU9Q00EvK9v
l0lbKg33b9A6JzOO21RTFo6fcS32MkomPHbrJZdJrM73prU6Ux8heWOdHrH4EEIIIYQQ0gUAUOTxblnycSebHpgqxJ+kDMYq4Akb
5v8ougckDcZKUAbrNA9I2mWA/4P48X4QP/6X0fK/CPwvhfXA4H+JN4bufH5eTMmEHpgkbaktn8AGpY0eRXkvybh30D4UMXwg3nX0
xtLXFzB+R5uEHe9LUh9IXvHXE3rWbPVBFyX+sPjS9IWcl1C2/C95jUHkuf+LIOIn/irHn2f7VwSdr3RBTF3IGDZCCFXS/1LzEf3b
kNbY5bqKxw+0TUWNf9RzoJTd/0H86flf8oi/aP4P/D9dNnNtiP8l55w7IArljRD4X1ItDymq639JmkMi6fhH1v6XOF6Bngdki9JF
7t9eH9zGBP13G0N8J1H8L0m9L1s9y79YmOfLsB2/7fwnMoJPIusY0oo/y5wvTgyXeN67xOd7ft+xFX+eeW2K4H/JcwzC2YeXRvzN
ZUqXW9j/RVCcGK5QelTF43/0CMV/icH30mj/8L/kr8fk9FuEEML/wvjqKMQPeEAAqgr+F/wvZYi/NkLx1wo0Hp/Hvi/DdVfVrw25
NgYhmPsI/0s6ZSJF9fwvST0DZfG/SEtzO63X5gba4vpCtuTof9D9L7Zyn/R8N9vcv1eW2P8xbN/mPf6bZvxh+7Yo49824897Tqe8
/S/1EvpfHP/DYyvu/6gTf2Xjd/Q4/C/4XxjDRggh5j8CAGB8rbLxl8n7sTllD4SouAeG+EePx/voCUpPLOHxHwe/a/hvcFUF/OJ/
ktI3chkCAu8L+V+KNe/PKPlfbM0VU2T/i7Q0p5NX0wHzAE2KfP0vSfOeODFdZTjPUdn8L37xbhlB/0caczqVJf7xHPw+RRz/nS6h
/+HJFfd/PBn/C/4X/C+V9b88Bf8LQggV3v/CGDEAMPcY8YPA/0D8xC/s+F96EiX2c4iK+l+2W4i/XjH/y1M51Qk8MOR/yatMkswV
U8ZysLGeovpfvPvRJOY46+v5Q3T/hJ7/ZWOB/S9BHoGnicFxcz2+q9yY1xvEsFEUd/6fLMY/ixB/XjlQNor445g2/S95jv/uEPmM
/07j/yB+/C/4X/C/5KarBf4Xr3a62sUYPUJIlNf/whgxY8TMaUX8HNuicDlDihR/GXOSFTH+sRJ7AaKOQ43SHFjXxByLi5MDqYhl
5Oz/3UrXKl2ntEfpek3Cgv+laB4hJ+Yb3NdPd+O/UekZWvzP1OJP6n8p2n53tv8m9/VepZtd1bX497kadf/Ldnff+8W3XeCHESWe
u7QIHod1+F9i34uJkOWNqv+lZnE9RfG/pBWDif8lyCeyQcQfx9oQMe9K1PIIyo0x7cZwi9KtSre5n90WEOOwGJLEn8X8P2lqg4g/
jmcr/jx9IBtc/0fQ55eEvL/Bkv8l7/HfeoXHf+Puw2dZ2P/ET/xljb8+IvGT/2Xt9bPdv7tEv/fj2RWZ/+h20fW93KH0TUrPcf9/
Z0XG42/XYr3L1e0Vih8h/C+MkeN9wftCneny3Aoe273rv+d62unNBa2vtv0fB4acp55XIf+L6XujStT4TfwNZfDIfLMmETMPjCiR
R+hupXuUnu9KP/6fKUbX//IC9/WNmrzX6S+07H8pUvy9Y/lm0e9/cfQiV7b8L0X2x6V5r7ZOiMp7X9YVKAeKyMHfMGr+F1PvQZJt
rg3xgeTp73mxBYV5amXB/S8HRbj/Jcoxkqb3RR9fPyTs5f94ypDfJfUDBXlftmj+lmltHqfee17fy1WiuPk/wuLO8vn/HTnHr+/r
LSnN81Tk+Y/qOcRdBP/LdInzX1Q9/8e3VDz+OvGT/6XC8x/VK5D/5SWM0SOEBP6XMo1d4X8BECPvYaulOPZdd/0vzy14/LWU4j8g
1nwwJnkvRq1tvzfks5kUxwrLwEzCHDhB1xDrSuJ/eWmC+Ivsf3m+8Pe/9PKfNJQOu+9F9b+MieL5P44ozbqvmyHX6b34jyodE/H8
L2MF978Exb5Hi/+40pzn8ycJM/9L0XNDRb1XI++LKM28RyJFb0Gacx5JUZ7cL3n4dYqU3yZODCKDOMYN/C8vE/bzv9jwvowLO96X
9dp481bRP86elv8jif/Fz/dS9/G7eHPa6OPpFxuOr8f1f5xIwf/Si3u6IuOffj6nLRUa/x0vyPhvlfO/RNmH8+7fBTf2qvofqh4/
/hf8L1Xzvyz6vH5MhcaqFwNeI4RQFfwvReu/x/8CIMjhJEbX/9Jy5VcGScqkd/8Sx/+SRxnYjl8k8L+IEZ0nIkvGCh5/3PwvZfUQ
h/lf9ni+uxSwjJeXxP/Ri6tt4P/wi3/ZZ5krIW3lWMHi367Fthoj/lG5b6hnlP9FlHheODGinpis/B8nLeasSSvWsHwMprGfUjrt
vj6jdJ/7+ltLMF9T0vhfofRtIecSE/9Hnv6XukX/i819aMv/Mu16RqZ95Ixh/Y8YfXffHjD+ZWM+KO+2X6Qt/36PP+Q2n/wZDyi9
UqQ7hvcdKfpfbsvQBxI3hu9Mwf8yXbHx33HGf0s7/v+qivsf/mfF438V/hf8LxXxv3yX0quVvtt9/Rr3dVX8L07M36PF/73u6yqN
1X+v9vp78C4glJn/Jck4Xxq5X8rmfwGA8tHzfmSNPv/R9xUg/lbGHiB9/qPvE6M535Mo8FwRVT2Xld3/8/0l3vbLI2rB8/vXCnP/
h8jZ99LT67Rt/gHDa/bXi7VnAPV2qYzxm+R/CbpXWYgwZ2QZ/S+XGMRvem4q433TMBZEtf0vC6Lfu/AGt1301qcftLidRfK/eOOv
BxxPP6T0xhH0vyx4/C8/rMX/I0o3ua/fGLLsLOIdT2n+o4Uh/hdREP/LraI/f8qb3L9Xav6XoHPej7ry++zHMvK/BM2X8oDPfEgX
i8GcMHmM/71ZJPO/1Cuc/yWP8d9Lhlz71AO+Y9P/Ms34b277X5cT048b/O4nRsj/oMf+k6J6/peosY/a/jeJ/RKf16Pif/nJBO1i
VfK/vMXndZXyv7wl4DVCCKXhfzHtX06rf7Aoecz94k+rPNLK6UxeGygjP1Xx+B+sePx1Ue02r56DB4T4y1n/3yrK7X/5aU13uXLi
/xnPd3/W5/dvE8X3Tf+c6OYl+HmlX1D6RaW3x/B//JLPcVmG+N8h7PlfotyjFHHeJ5v5X8oWvyD/i++4a5L8J78c4H85OaL+Fxni
f3mtiPecT1bzU6WR/+VXQuIftv/K6H85L2D5fmWbd/6XnpycKIc8720Qg2PAvfd+1dXGkO9F8b9Ejbvuyf2i+1puEf2+ni0xc6aE
xf9rSr8eMf56hDmhguLe4vp7suiDDYvf5L24/p/pnH0/ecdfzzlu/C/p7f8qxv9Opd/w0f9i/5c+/t8c4fir3v79b6ULYuq3GMNG
CKHM/C+1FMfC0pzTOy3/S60C8Wc5FlqG2AEAkvBUsZbnx3tOfpfSu5XeE9MD8ttK/0d0n/39HaWHChp/lGuSMbE2X9Z7Q773Pp/l
OP9/vxid+Zo+IOKNuf/fgsX0WlcOHxSD/pf/50r3C/yu0u+5f3/X/W7v8w8F1KmijPl/2LNd3vi9293zAH1EDM8RE+ShWPXEX7T8
L6sh8Xvj8/PPbDdoH4sSf5j/5YMJ79WizvVWND4oquuBGXfjjztOf6lYy4vlPdY+ajlPjSig/8V7nLxNe92bC+ljrn5/BP0vIiD+
hw3bkjz9L7YlDTyFpnHb9r9MR8w1EZb/xU9/4FMWcbx13vlwbvOJQ1fQ9lyZcX/mHyr9kdLHXUmP1yFq3Hnrj12Zfv8TSn+i6RPC
zP+j+37K3J/txPun7us/84k/zP+yZQT68514/1zTJww8UKM0nhE1/lHSXwQc/39ZoTL4K1Eu7w9CCCGE8vO/fFKTMPQ8pO39KIv/
o1bi+McK5IEpY/wAAMKS/6M3p8OnlD6t9Nei64FJOv5ZL1n8SdrqvwkZdy8yn1H6Wwvx10Pi/3DBYn6bWMtb0ttGr//F6+9wPvs7
j1fmKSWp+3/vqe9+8Xv9Lz0PkBDx/BH1AuY+8dvuekgZ3JUgflHQ3C+mc0PZ8r+Q+0WM7FxIvXulfxjSFtratiLOJdQ7hi6PGaft
bc5jLqWwtuIflf5J6bNDnjkpu/9Fj/9z7t/Pi2L5X4L+f1vC/rx/9qz7X5S+IKJ7q0x9Ab3tX+/+/WLOY+r/KoI9DlFinyppf+6X
lL6s6Uvafho38L+Ml7w/24n5yZq+LMz8L6PiA+nF+xXP/6uiLw/5/6j7X77kE/9fVqwM/k3p35X+o2Kxe/MA4f1BCCGEzP0vwzww
ImXvw1c9EhXwv+QVf1H8L2WNPw2IvxzHP/ETf1r8p6u65oGB6HxNrD0D/l+i+P6XzwR89vUIy/lvsZZDyJsX5JGCxXxWG3zsjNHI
Qf9LTa75P5z3x+Sa/PwvznLWSf9cG3l7YcbVdq1XqitNSP/4k/pf/P4vRHF8QPo2T2r7yRu7twxEiv6QLJmS0f0vd41Qm1wXkFbO
EYdp9eI8j4ryTEJWPhh9DHSDDK5zG+Wa0tofWeeS8bYlm6SZ524U878Mq7fD4rftf6kb5ExJkkPlfBltzqOw+Mcj5Inw+/wqpVsz
7s+8wK3rF0oz/0vvO5tlMeYCSsv/UjeYD2tU/C+vEmb+l2mf43QL/g/iF6Pjf6lX0P+yxW37L5LV9L84ZfANFfX+xNVW2f+3arHr
oj4ghKrif/mkSOZ/cdTSZMP/cLF6cYks9vi/Lf+LLGn8gvhT6QfPMn5RUP8D8RN/1eJ/lztX0aXaPchl6vXlSldUbEI4k5wWZSLK
OfJRal8/2tVj3P2+Lcb+v9LHA/JYWcwx8N7/HxZrHoHHuduqz38U5H/5aW1Zj3d/9wT194na2N83yGJ5QJ6ktucbpX956PGbeiT0
71zl/vbJslj+H4enyPjb8g5h7v8pahtRF9l4i8rufzHxW4yVMM9XUl9IXQzPOfJiseaDmZb55n/J2/8SRpD/xea2yBz0QcNjIW//
i17+QYrjf/mgYZ01id+m/+VpKffnbZdr8Q/zv5j6f/w8O8P8MG/KaX6Vp8q1ufSeJs39L3r8+5V2yHJ6QXr+l6vlcP+LHOJ5Kqv/
4ScM/Q9+xyr+F+In/0u5y2Cnash2KV1TUf/LbhX3tUrXyej+h6p7P6pWDlWOHf8PQvhfREz/i9f/ENf/gv8j3/jHCtb3W1X/i8D/
QPzEX9n496h4r5eD/pcbRsD/UrPsfylb7FGvE7zxv9f9+3S5Ji83yvTOy8LydZJ3335I6Y1Kz5D+/p+T7veeKdek54np+V9uUu/v
lXb8BmnOw1gP2N83y/D6v099fovSrdL/Wt4b/0nts7Yolv8nDkHxr3q+d1uB28tnpbhtz3ZzC42C/8XEAzM2QueNpP4XP6YT+l+y
8sD4+R7i+H9623W7enGHjJf/JQ/PSpT4o8yDFDf/y35NaXpg0vK/mNbVMP9HL34bOWAuHtIPtxjymTeHymTId79JRiuLoPifI7se
kLo7F1AUH8t0jvPJOPHfqfRHoisZw/+ix142fULpTzR9QkSbB6rMsffi1/PffEKE+16kj++pzP35JvEHlcUojGdEjX/UvB9+x3+V
PCB3ud6Pnp7LeDb+B/wvxE/9NyoH2kSE/yXdsa1Rm/+lZrEvMI/4xwrS58v8P8z/QvzFiH+dK+KPn9MsKr15jpzz8n7ZVe88fTLH
+thKWAY250nM4/zUSjDed0AGyyaO96UnW16YpOOdYbHr8Q8rD6fuP8/9/JvlmoLGsu6Wg/LzxZQlfp1XaEo7fpFR/FEIi194Yr/H
87coPF8m9474jWcfUXqBTNcTZ8MD+I6Urt+L7H2p+UgE+DDi+B/y8OXELQM/78cLfRRUBkJEy7kiIuZ/6f2+tx1R9kPQeod5X2zG
71XY9ZdfX1BvLNjZBhMfzLhI7n/R19OTTf+LTOB/0X0wO+RabhB93HjYNoXlQ/muCL4Sk++FlYWI4X9Joumc+zfHK+Z/GVYWw47T
F41o7MNy4PT2+YsrNgY0LkbD94PW8n54dR37dqgOVnzc+1DF/S+H8H8QP/lvOBegSvpfREzvS9kpiv8jzphk1eNvjaj/BSBv8vS/
jFr8UfwfvXwN36IaxZfItTmR7pX5+l/ymiOwXpBn8ls5+h9mZHQPjFdJxz3jeICcmF6q1PC5r+rFe0AOvhc25v8pTXrdOOwu54js
6m659rr3fxvjvlHjbwTcU0aJP2zuo1nZH7/ugflj9bcp1/6fdQ4c2/6fgbke3L9H5Zr3Za/ns97fY3Jtjrk3uj7DONebrRz9P+8Q
g3NZ9XRcLW9WDD/+486PlGR+W6/vY87iuWzYPa0ooPelPsSHYep/yeLeRfdjJPXBSEv+lyhzDokE/pf9hvHbyP3iXdcLLeSASep/
8W5Tkpwwo+B/8fPDRJ0DyfHB3B/D/zJtYYw/D/9Lnh6YaZ+8J6KC/pdePp6q+1+m8b/gf0FI4H9h/B//B/FT/8n9gvC/VJcizP9D
/PH9L60K77sWhy/7XaTrAREV98BkPfePkwPmZepa9ISreSkqN/ePt39+QRZrTgqb498m4+H1mHlgkvpfkj7778S06Hpg/PwfB6S/
JyQIx7vgzAP2KXeusJ6HoaVeLym9XA76X9oJ/C824n9piP8lavx+1+7j7jKW3Bh1/4vXD5NH/d8uhvt/htV/v/hXfY4NJ8Ypn/Je
1eJflvHzaUW95gw79usivtdju8cHs6KWtyrNjv8k935JrrlPqm04pXRa6UwK/pdVkb4HJOl2Tsrgso/jfxEZ+V/8xv6jboccMvdR
XP9LUp9eWJn7+T72pzA3kJ//Rfd/ZOV/0bXfMH7TcjDxv9wn8/W/fKt2fD7HMG5TL4yfD+SQ6Pe/PF6E+xdM5xUKKg+Rsv9F37aL
CpD7pR7ifxHkfxnJ+Y/iHhv7K+QDmfZ4w/C/oCr7PzrnYvwvlc99gf+HOoAPBCH8LwAAIArp+8LvQ+yiQP4Wm2OZRbw2CRpLCYt/
mP/FO/Y/LH5vHhi/vDC2/S8iof+j54Hx8z/4+SGCYq9r+V9O+uR/EWIw50vS/C824l8M8GM4n71DGxcP839sk2bX8S8P+d7dMvu5
sA6EbM+BCLlQTO9j7tbK1Csn/8srlB4WXd/UpzJo6w5Yyv9iEv9bDY7/uO2r15cQh2+T8def972snzcjybxVo+B/0fOhRM3zacv/
EuazETH8L0HzHwXFb8sLYzv/jV85xZ3/KEr8+0vuf4ma/yWKDybIz2Lqf/Ebuy5i/petorieB9P48b9Uz/8iK+oDCWqjEP4XhJj/
Bf8LQghV1f9S9Vwb5BoBgCJ4IEa5HfofcrjfZ5TbYOd8/O2yXB6YNPwvDvfLeP6PNOdSSsv/4t2+r4V4QPS46wb5X2zFH2f81Ynt
ARnug/DmPXllSG6Md7h/nyz7/18P8b/crSmP+A8Y9CcckP7HQNDx8QLt9bu08vDmfOnlPdHjn5F2678N/8swvkP2z//j1XuG+H/0
/C/1mN4XkcL8T19z52Iaprphm1lPKf9LzYIH5q8D4tLzomz3yZOyfUhul6A5sWzkhOnF+cIAf0IUJuXgdooE/hdTf5AYkseu578I
8/0E+R/ilIX0aU96/o/n+PgfTMsgyP8ybB7LJP4Xv7mBhs3HFOZ/2VEA/4uM4H8xjb9K/pcgD0zPs3K/zzHa8798p7Qzl1De8x+t
F+X2v4yiD2KLof9l1D0gfseG/rdKuV/qWsyHKj7uSfzEX2X/h/4X/wf5TxBCqOr+F7wveF8AIH1eJaudC6Vu6P+pQvz/U3bnQXqj
Nr4rRtz/4vBdIbkKToq1Mfyoc5jEnfMkTf/LQD2X/WPZQfXjyRH8L72x71fk5H95teuBGeZ/+G4Df4rz+WvU975Hdv/W3ePkjaLf
//K97mc9D8z3Kf2L+/vvl9n7f4Lyv/T0Wtlfx6PmwRAG+V+OyeR5MtLwv0T1qNV9fBOfMsj/oue/eZ1bf0TO/hcbHr261rbVDfM/
xakHNYu5YGx6FIPuZYf5yOKc42z4YIThPDxxvB9x9vGYGD4Hrk3/iwjxv9jI/yJ8vC9x/S/Pseh/ETnnfwniAqUfkN2/Xv9LnPjD
ymGY/8WrqP6XOOUQ5n+JOgfSMA9M0Lnwu1Ia2w8rl2Hx2/BBrI/g2cnK/+JVUPyj7v0YdlyS92T0fTCMfyBE/hvH83Co4t6PQ8x/
RPz4fxDC/wKZjfcRPwA43EARVJrXy8HxTEdXSjHS5wOT65T3aHPefCpGHgcb/peo8UfJ+2JyTeY3xuvN55GW/8VvHgthMP7/BtcD
c7vrBXH+/1JP/KZj0s53flCuSfj4P/zmPtL9L1nH/2o5POdL77i/SUTLIeGN/24D/8u2DNsSJ8ZJg/ijjNn7xX+lJ/+Nvs7e67ul
nRxQafpfotyTecvzXjnof7lbe60v94ek3XmBRA7+l2H3s6b+l2HeD5O5kGyUQRz/S9h5I2r8YzFi93oh8vK/JOnLCPK/CB//T9C+
18vjhbJc/he/8X8RkAPFNP48/C9xyyHM/2I7B0xvPRNKUzH9L9MRvS/DyiYs/qTegPUFGW839b+MugdkPCT/SVV9IONafhzGAxBC
jP9XL/6DFS0Dv/1f9fir2gbQHiL8L4D/g/gBsuaNkjKoCitKP6z2948ovcm59lT6UaUfc+vAt4ri535J2/Oia1muzaFxQq79XYhw
zLw54+Mrbv4H/drsHUOu1+rC/tiyzfjf4GrR9YI43pdGSPxB292b1+TH1e9+Quknpb//4y2eOY90iZzi1/ffG3zin3Nf/5Q0P24c
X8eDnu/34tTL4C05xx/V/xG13dCZ9cTtF/vJgsf/VvX+T8t4x7Lz3s/4/PbDIjyvlCiQByaK/+VfYvqHPiz6/R9JY+/N3SNy8L84
58GflfHLOIr/R4pg/8tzYtQDG/6X3hi2twy+Znjt5C3voO0c5gF5juf/WftfenXhBrk2t5jfNgzzf4ghPhDT+PcX0P8iI/pf9OUP
87vskMM9MEE+lu9KMffLsPLxi9+WH+JpIr+5kC42zH3S+3yz7I97WlRnDqCequwBwf+CEML/gv8F/wv1v6ptAG0iwv8CAv8H8QNk
yOsogsrwAu0cHDTHXk0br43ynPbb1HXszyn9vMzH9xDV/9KL/fVyMH49H45JGfyCZw6hX5T5xR/H/xJWVkHxm+YBeLtbLz6mXv9+
weI/qf7/SzK8DIL2vR7jWXcA77Crm5T2ymh5drKO/x3Szvp+WQbH/9Oy+G3iitrGL6i/v2K4rb8aIYdQPQf/SxYeEMdD+X7t/y/w
eF383hMF9sD8mox3DnnI89mvy+Dj/Qdlcv9LL16bHpge71J6rTDPe3JO6sNfEF0PbT1kfqh6TP+P9PHAeOM39cH4eUCi+H+GzVXi
+ANfIs3mfzLdThMPyHM8HhiTefSSxh9UBib+lzGfvGYygQfmOUPmhAryv4TJhu8lqCyGfTeqB2aYD6bnrfD6K94S0kd3awLfS5xy
GsUcKMPKQv981OeGCctN9E7GQBBCiPF//B/ET/0nBwxCAv8L4P/A/5IuvyGrG/v/ktVuk4raJqd1zL+8wm3eb8rB/f3aAP9LzeN9
GBuhuj4s/iD/y5iBB+h/Kz255G1KTSuHsPi/2/W2OLlRfkvpXa5mfcbD0+KBBOeud8v+cekw/4s39pYc9L8sudL9Lx91v/PzSp8t
0D5+j7b9Udua39bakf8jg+P/nZIcB1Hif0hGnzvsUwW/73ltgja0lx/pn9Tf96q/p12v26pM1/8iLHpgXmup3mS5j23Ph+Sc694n
o+WxyOK+zLsNYfPg7Ne2qRbBb5Bkjh9vubxE2o/ZdB4g3ftRSzl2G/MgObx/SJ3bHyP+Ivpf/Mrlre61YhL/i8lcSHH76aYT+l/C
yktvL/38Lx8oUb/4LSLeXEijPO+RSb2hLxwhvBDET/4H/D/EX9X4OfYRwv8C+fk/Pq90n9MnU6H4nfk+/q9qgz8oq1c/f1tW9/j8
fzL79ilOHU6j3v+uzGY/1xLGUksp/rLU8TTif6tP/G8LGAuriv/lbRb9L1ng+D280lnnKgv/i5ffk12lOQeSzfjrnrwMtYBn1f1i
/5Ac/H+v3nxIy/3yZpl9/FHbQRttjV/8Vbu+duLWY3+s+/oZBfUBfacMPgfE4cOyP69OL+aPyPS9IHH4Y5E8ftO684Myff9LEg/M
STF8Ppqwa5SaQXsjYvo/TDww+th/Vv4X6fGaCB//y7Bd8lGftiEo5jAvSJj/o2gS7vi3CJkHSPe/xIlfL4e4fo00/S/1kP3t9b8k
9cFE7Z/7mOyqnrL/pZd3y/YcSEn1+7KrtHwfsuBzAQ3b/3F0v6c8ijz3z8Mq9j+Q1Z336A9V7H/E2BReiAKOC4/quKnpmDhjx3gA
8L/gfyH+8mqPJtpC/C8ApqQ9FvlGEW9++7LG/3EZPEb8xBHOC+PEt+L+/WNpNq+HDf9HETwgpnHWLY4LFS1+nSfIbMZU48aflv8n
6Pn8TwW0N0Xwf3jnc/mEz75bFyF3gQiZv8fP/5JnGfxJwL2C7oGI43+ph9S/KPH7+V9sXfP9Sch9Upz4vfXAifVPZVd/pq3rz7XX
f+G+/ku55nXQpfs/zlqMPyj27UqXxMyB4xf/X6nlfNJd16fcv5/W1v107fVfq9d/ExK/LQ+MN/aXykHF5TOyv/7/rbauvzO4L//7
gHrgjT9uHdBjX7Xcljix/6b7t1cO/xCxL+IfPXH+k7R3HRE19ijej5e6vrHfdI+dXh36dEj8n9U++5ynrpuco29IOfYo/pcH3H2u
/3XOdZ+X4X6RJNdoQXXgn2V47KY+GH3MX0T009j0dbwkoAxNysUkdtP8J/tL4n+JEvv+iPEX2f/Sy5HWaUNEf+xB643rf9HnPprO
wf8yPiR+b+x1n+2dLrH/pW7ofynKPEhp+F/0nEJOnA8UuH/a8b48XGH/y784c4JK/CJF9n+M0tih6XwoWY2bf1F2VbQyGPV5Y6LW
f8ZS8f7g/yB+/C/ljB//CxTN/1GW2IfF33JV1fip/+HcZzAfxXfIfP0PaeY+6uUC+VcV45ekvw+sbjl3SZHi78X2ZRmcG6ou8t//
Nll2rzW/IgfHXvQ5W/7N55nkIrU5Jh6YsDH/gyI4/t+S/f6XtNvdqNdMDxh4YIbhxH+e+/3PWTjv/Ltc8744+ndXJuPfUa8Xk8Tv
XV6nr1f7v+N9+Q+lr4bckznel/8M8H309DXZlfNZGvlfJj3rvCRm/E/2/Oa/ItyLHpFr/o+g73woJf+sLQ9Mz/vR83/8bcR78a97
4v9v9foRuTaWV9Q8OJ9wY36uWJPweL1MdNaN//cCVER67ccmb87HWr+/K47/J4wXiGzmQzKp8974/9t9fZkcPr5v2/8iYuaA0b/n
9UDE9b8cHJKLxEQnI5afrHXvRaL6dPb7zA2U1P9yqYX4TaXn+niNjB97WPxR/S8HRbxcJnF0WHblraMm25lW/pfe/q+pOjlWs+d9
8Ss/b/zjPl4dr+/l/oz6J9ep2Mdr9pe7KaRcitQ/u96JvZbuOiZqaypa//Rkrauq9s9P1brHQFX9LU79n66Vw/+QVvtXtPiDPg/z
yZTF/2ISW5zvjFpOkKIcH0l1Xi1+mzcKvoFDFfc/HML/gv9F4H/B/wL4H+LFPmbgfWlVNH4hRs/7g/9HlH5Oibz8H5t93ns4pzk1
8vS/7FHXmhvUBmx0N2JTzX9s6q0hx1+SHEi2x3CjemC81x9T7m8e5/79iuda/GQB2h6/aycbHphpz3dfrI3/RW17h41/1wsSv74M
J9bz3Qp6Qa37/17+lwtD+ic217pj3ltqa/6Xi3y+v7WWjv+lF/8lIroHxlv/L3VzXz3F/f/FapsvqZl5X/T8J1n7X4QFD0zd9f/8
seYD+mTEe/E84xcJc7/4+V9MYv6UHIzfxP9yaa0YsX9VdPO+fEH65wMbpstq0f0vRbrv7eW9+ULAnK9R/S9eZiLmAPKrF6Y5RGSA
/8c0B5ifJ+N2mXxemyjlV0/oqwjygMgS+V/qCeIO88AErTfIa5Kl/2VJdlUPmfsoLFeIqffFq8trwZ6LS0X0uXzi+l/0+L0+kKtE
1+sy7Y4VJO1vvELF/CiPHu1znfOYiGO+22r9f4d5XzYN8b5MB4yV2OhzvbLm/zeJHlvr/5vWWFERY3f0OLWcxys9IeX4nfHSnqoy
RtCLV9//h+To5n/pjQXqcXvj0+tCmEegzOOhhwy8HYdK7n/Iyv9S9jKw4X8p0/GQdP6rssRN/hfix/9Sbf9L1ec/2hwwLjkKpOG/
qPrY/xj+H+IXeF9EyTwwReSncvL/5E1vXqMHlTaK4Pl/yrL/o3pg6gHxP9HdUMcX9Aq1jHer17+jdK8sbg6cJB6YBxO2wSJD/4vN
+Osh8X+D2vffbXDt+iT1vW+s9ed/uarWlf69J7vfOZli/FE9MN74n6K2cXut+1dEvIbPM/+LSOiBeVDLf3NQ878ExRGUF+WpNbP4
n6a+9yuyOP6PB92xzudqf8PiD8qLsqNm5n8piv/Dif0NbvwHXf9jb8zT4R0+MV5di5b/xc//UST/S2//73DPl95tM827YivPy85a
9BwwIiQHTpz5/2z6OuoRy9CG36QMcx4lKa8oPpj9MX04cefxSTIHVND+j7I9pr4XW3lHxoUdD8wuddxfU/Nfpp4DZren/b3W/f+E
MJ9v5zqfNnxPgAdmmF6pLfd69/fX16LP/xO0D9KY/yjI73Flzn6Kd+Y49mEj9htq3XmybqhVuz+fOZDyG//PO/6n18yVxvxHw/wf
acfveOBuNNATaun6X6LkxxlF/0vZ44/ii8h7frAi+z/w/+D/If8JIv+LGFnvy1gJ4k/b+1ElDwTx438Bgf8nIduk/1hV3fWDPKNW
vvijeGDqIjz+uscnVHRs5IGxQW++I+8cSA7PVJXgPQWJ33v9eZPatr1Kb5Rm/o9e7osnefwvvXGMm90+rn3q76tEvzdCFMADUw85
BkRIno+ebtH68G5Vr29zy+FZta7yyH+SJA/Mt7l5UL7NZ/8/22BMY4cWf5j/5XUFajO+mjD/i5//Iw//W9zYf1npdrW//ihm/pdh
dfwlBc35481/0zvf3VGL7n8x9TMELVPnp6SZN0UY+ljikqXnI8z/kvW2OPOcvicn78t4Afw/efpfvqmW3P8ynsD7kqf/5Tm14GXq
XhDH7+LoaYbbNyWC/S9eb8l1CX0Ld7pjm3fVkpWh4wNxfD7TJevHzSL/S5H9P3e6+V/uwv+CRPrPxJuObx+U2fmDHF/Lc0Nk4n9J
ktvDzwOR5fwipt7H62vxc8BE1aER8b9E8fiMgv8lCw8R3gp8m0XZR5z3Ef4XIPcF/gfip/4DZMFZH/9HmTH1wDjzP73RIP6TJYq9
CB6YceHvf+lty5tlMeLXrz/vU/qs+/qxMvr49/7a2vj3gdqg/+UnMvC/RPXA6NtyU2+stTaY/+QvQu5Nn+fG+M1a/HfXumXg/P/1
7vfuqWU3/08cD4w+v9lJT/k4c9xMesqg9/9efK/X/A/Pr3XLQC+fVc0b8YOyeO2ln//lBQZ9ud48R8P8LycLdn75am8+Cm3/vt79
7IU+8ev1YFL2xz/pk//lZIFzvwjX+6TH/3r3WBaG/gsRwf8SN4eMiOl1ibr8KZmPB0bnRbX8cq9MacdoHt6XF9eym2+paP6Xg7Xg
uZ/GM1Re/pewZR5SZfMBuZbvpZfz5VrXI/IBGZxbxe/969zfPc/9/7fU7Phf4sov383uWvn8H3HlxLvF3c/0hyPbOiirkc9ma8B8
UIdktvlfbPhfbOQ4yWP835b/xbYHpuxjzEn8UKNYBiZ+OfwveCsQQvhfRnX8X+D9IH7qvxjFeXlEhnlJql4GVcQ7N8OU7Pd/7JXl
imdzRA9MXQyP3/HHXCHL1V6k7YFJEv8bfeaRKlr8Sa5LD8v+XDC63i6zueaNMxdSjxsSrjss/izPRX4eGBMfzE0WPIBB8b9EBbYg
h/tfajl6IXo6LO2fY+ru3FKrBWsvX6226Q2ymwPFOUZebTF+Py9l0e553+Du841uHXhARpt3yKb/Qxh4W+SQvyKmt+Y5BfC/iBy9
H84cWDIn/0tRlIf3JWxbpCV/SRr+l6jlZFqOvffvra35QXrrnKn553fp+WJ63pir3Pc/IAfHf3v+l1tFsvwvWwy/99JaV6blWLfs
fzlUgvGf3j5upOCB8caftf/ncK2rvMo27/1/pOLxZ7H/g8bE85j/SMrhenrNTi6QqP6HPPwvs7Wu4vhkkvqARsEDYTP+Kvt/Rt3P
UvV5dBBC+F9AkPuD+CGi/6NG/JWuAz9VsZi9z6Y/6P59nAz3yYgRyQNTN4y/XjK/2KtlPA/IgyPkF0wz/rCx7iVZjDbYzwOzGiH+
3jwYpm3I31uMP00PTBgPimzm6LmhoOdhPf6lFNv8ot7zeeOvu8eBo3c7+00m172y+PF/ytCLIVLyf4gQ/8uw9QoRP8fMgwWY/yhP
/8uDIh//i8D/Emub0sgNY9v/Ig22d1i8QflcnHHti4bketHVyxMT5HNJw//i+F6e4SrIAyN98r+YeGDijutn7f9o1roKq0em+7Bs
vh7H99CbiyzIAzEl4vs6zqt1VdT8J0cM4o8jJ+ZDsvj1IK349ZgPycGx4bzGwZ9eG5SfN+bptfjj/719r+e36R0HRfO/HNX+f6wW
z/+ix6/H7t3XvXIYNQ9E1f0/cf0vpvOojcpcRvhfEEL4X0CMiM8j6DPiB0EOFOv+F8qgOj6Yk4Y+gJMlPla8HpgDcvg47IOi3P4X
EdMD0st/8+CItJVpxV8WD6KfB8YkD86DEeb96n3nuNrw31LL/Qm5lkOl5xv4qPv/H1affUH9natldw6KkwPmQUsej6D7m3rBj6te
/P+o9Br3GPp+i31KqwVvN5w68rJade95j4eM06bt/RAhHpgknooo8yZV1f/i6F2i69Gqqv9FFtD/UtQ5kGz4X0xjDZrX6Cr3/09z
//9O6e950X/r+Fyu9Ilnj3r/0bVs/S9++XGmXeUxH1AaHhgT/8t4AWJMI/bDhv6HaZFeLpBR9L+YjH/qvoC8xkUPZxB/kcb/h/lf
osx/ZDr+X6R5gNLwv9jMf1P1/C9V8r+MYg6YYTGEzQ3FWDtCCP+LYH6jkuY4sTlnfFn3f1HiX+cqa/+PqED8SajCMUL8IjX/ixgh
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
eVYcijw2VSQPTJnKoZXCnIF5xD+W4xxIee/rqvpequ77sb3/y3wtY2Pfl8n/UqRrOlmha4yieGBEyf0vac7tZLNcqpDrJWnc4zl7
YWQBPDDeOV78/CpfHPJ5LxeMqVq1/vH7LGJOe44bbz6YYX/D/B02Y/6AHD7Hz3m1rrKK3a8Mpg3zvJh4frYY+lucmHv7/5Astgfm
lpCyqUfw/OixHdLGh3v1YJT9L3psvX3vl+8m6P+jEv9Bn9hG0f8R5Oc4VBH/S9S8PlWMf1TzvlTBz8f8VQihUejLrOWQu0aWdNwI
/4fdfkC8P9UrAwAhyp0HRFjOgVKlMgjzv4iSjX+XcTy2CP6Pqscv8P8w55Vg3ihR4evgvK6Ny+Z/SXNdZZn7KQtvS5a5b6qS/yUo
3t68RN7+xIkAf8IrXT/FFm3Mfdozf43+/Wkfv4yfzyHLeIucx8N2zFnkf0mjHOLO+dTL//IBWf6cL9MR53y6JWbem6rkPql67hev
/2Vrhf0vW/G/BOZ/GZX4k+zTKnt//JaB/6X87T4+CYQQQgghhBBCCCGEEEIIIYQQQgghhBBCCCGEEEIIIYQQQgghhBBCCCGEEEII
IYQQQgghhBBCCCGEEEIIIYQQQgghhBBCCCGEEEIIIYQQQgghhBBCCCGEEEIIIYQQQgghhBBCCCGEEEIIIYQQQgghhBBCCCGEEEII
IYQQQgghhBBCCCGEEEIIIYQQQgghhBBCCCGEEEIIIYQQQgghhBBCCCGEEEIIIYQQQgghhBBCCCGEEEIIIYQQQgghhBBCCCGEEEII
IYQQQgghhBBCCCGEEEIIIYQQQgghhBBCCCGEEEIIIYQQQgghhBBCCCGEEEIIIYQQQgghhBBCCCGEEEIIIYQQQgghhBBCCCGEEEII
IYQQQgghhBBCCCGEEEIIIYQQQgghhBBCCCGEEEIIIYQQQgihNYkdNXEWAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAASsl+IQSlAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAUA32CyEoBQAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAACg6+4UQlAIAAAAAAAAAAAAAAAAAAAAAnMX/AgAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAACVhvxCCUgAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAA4y3xPxE/8xE/8xE/8xE/8AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAa+4UQxE/8xE/8xE/8xE/8xE/8AAAAAAAAAAAAAAAAZxkHIX7iJ37iJ37iBwAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAoBZMTorm4Mrcy11yeulYIURsTN8+1nyInx8XN7YVWe2pcuExOiZtXVtpzh1dX1Hdr6p3xdWJfY7mpXt08PiVu
bR5trM6v3NU47XljbtH5+cQ68dzGQvN8sTC32DzSbhxdueF4szG/cnxtMfc/s28xZ89++7cHLeZCbTELrZPNBRWEGNsg9rWbzdlb
Wq352dapzvfH1os7Fu9U33D+s25S3NlsLB9vtu+4tVcAznvq41saq51IuqFOiLsac4vHG4uzU9J5Q56n1rqy2m7M373UOLUoJ+ti
/9Gj2ucTYv/is9ut1cVZuU69PrXYbD+3eepcIY+JA63l8TH1zUeuefHNQjy87wd+6673qdV8c2ulsTLXWhx3yvPN23e9r7O0urh7
bmVlbvFY5+Vq+2jjSFNOrhP3NI4tdzZQreOeRvtYc2UtjrFN4p52Y7Z52+mlZnuuuXikE83YZPfde+aabfeHz1+ce/lq845bX6K2
/BPqh3KjONJYPDB35MTq0h0rzYVlMTktZptH5xbnnC1bnqir350vnrxW4KoAm0tbB96Zacyq/eTz/qnjcyvNS8R27/vq30a7OXvJ
4C9mzzQbh+ebl+qftOdmO2/OnFK798xF+kfzrdZK920VTPP00q3t1tJti86XZ6XcIo43lu9urtzSF6ScmBJqgarqH1VFs0l4tmDq
QjG3uNJsLzbmb2ktLLUW1TeXYx4d27xHxzaOjoCj4/bnXdk5Ot6+6zEDR8d7Nr84w6PjkOnR4WzaRr0yHmmd2uL5f/fIiFk3N4i+
ZfnXzKkpsaQW3Gw7DfnEpfpP5ucWGivNmZON9lxjcWVSqDWo76m3Ji7Wa72zd3pfqjsROtWKGp92jX/zz/7sXqfGX3Jgz0CNv+ab
Lnh/djX+W4JqvKTGcwVkr8bf86uXdtr4r7/shoEa/6THX7Mvuxp/r2kbvz7SFZDN65mgq6mUr3Mm14u7Wp29Mib6Md/PQjx0k7j/
b9T+/MH3evfzuaWt7WfPzu3to/+r9tEjzoL79kjnW32RbdEim3dq+MyJxdZK1Ms4OS5uUaGtyNp6cWtjoXGsee54u0JbwTF1dDUX
Z4632svNmYazBDktXthYdsq9Ofv8JelpKtatNRUfveszN4/XxS2r7bZzwIovehuOL8ZqONTy+xdz/01Bi3m0thhVRkdOHG4cOTHT
bi7PLa80nIPGXei//93PJ2yN3AV98jOvuMl4QY/Sg3TK96kvW11QtworqriOqYj9WjhV2Lccby6vdCp8p10O2Y96KS43Zmfnm3Kd
uHu+tSK8+zB+ZeguUHoX2NcST5yv/nNSFVOrfeYFzfayqtZ1cfVTd1771Gt3q8PijuV71HrUMaY12L1jQW+wncbXvY/vb7DHptUb
7RMv6J7fnAOy/6Ce+Ycfu1GI49c8feKu3/A25tqB3Vu+nBIHnK1cXlGbLLXD/Eff9KZnbnnFH+772tk3DBzmd4h3nrtk7xS1aqa0
ln2zuPvE3NK+1uwZp7iev3TMaaett/L/zy21sbpwC6PWPSsedhqxF12k/efgkrOxke+HO7v+ooF3Zg43Dqt2fbvf21sHv905d/h8
/dTc/KzP11ec6nHJ4PvLbkEnP0F0lhfQgsoxcetcW8pJ50/ziFMwcmK8U7+OrhfHVxfUKq2cRO5vqYuF/6NOIr/rcxJ55z6zk8gf
GJ5E9FZsSR1NzjKjnCHv9xw8vmfFCRXQR9WGfz7BWfEPfQOacA7WzXqV6LxqtFcCo+x9IShK/QQZ0h5eoi1ydq6x0FJX1seb8wvN
lf42UEyNiZXGsbG1BUQ46/YWfMRp65fm1fV8woVf5rPw+eaxY6rglxMu+mKfRR9WV3VGyw270Xhor+dE3/eG+Y3GTUOvFx4yvV7w
u6fwno5CiuoCbfkr7U41NSmkiDcggeev7gH5HnVAvvO96kJNvd0cmxJ3NpZX7p47pg4H9+zivH/H4mzzdO/2yNsUvS/8yE18Gvuj
3mks/onLKae+M0nnamXG2Y2zRmeHi4Tvb2k8aDyq3ni8J0njUX9/yo3Hx6M3HpLGg8aDxiPVxuOLey00Htek3Xj8cbkbj+LUa2Gz
Xlushre757AXFfoc9meluwAeU93Mx5p7Hzx71nRMaZ1eMd/S11H8I96O4rcUpaPY6QG00lGsNmav8YL081xjZcXZtNluI91p8edb
7U1q192yurzSWnC+rw6fudnFuWPHV+QF2tsvmFueU31VUnXH3nqqOT+vam6vwj1eNA/vbu7YMXtk+64djaPbr9mze8/263fv3rl9
15HdV18/e/T6HbPX7VYDY+qgO7Vy/IDTHau62VQn7/I+1cUnA3pxkx7QQ3tkn/1Dz1QH9F/uW/767z8krxDf3DzVaM8emG+cUd/e
v/isufbyyrOchapQpfc43nPJO/c99PTz3pvicfyJgf7YyWT9sesHxqMbK5s9/+90um4ZeHNeVZvNeper867T4Trw+5XO2ITnm8fm
jq7MHFWtQMvZN9HHthsrJmPbgYPW46LdOuM00LGal5f2NS8Dlo2XxmhePvqRjzzDSkvw0Y/c+cxYQ0aqdJrtU+oCvT0z2LoI75le
DJzp9w5tXdIbYu/vUlZF8Izn3fvjNzp/Q8ZnDE7vH715y9gH94n7bxsYbn/pt9y1L+Wz9sPJz9rOeMuFfWft06p5X5lXx7z7qjt2
smHt//OrR86cL7b3/ttanJlXhbdx7Z1ZtfGzF6z9YG5xplNrnB91d/cRd//GHEjR7y3clST0FI4HH7w7bBy8qVwb0CJYbRF+++yn
v9NpEX47WYvw4Zs3Xui0CM8aaBE+/TcfeijlFuGLScdjZfL2wRmzp32gfShH+xDo8ehvH3Y965eu+VUxd6PfvUSU9uHs2b+4+bZf
+4BqH5460D589eyutO/zP5m8u4krBloEWoQuHzrbuvHYhy65LtkVw2duvvAdH9h3nrhqoEU4/civp30P8amBKwaZ3MEVsX04cqax
WJb2wXTsTB+FWmyuqNqmnMV2Rs8e7btoa+NnV/gu3tII2qW+Cy/bGNrkpGoJZjs1x+34WS9uXnBCdlpYdyVbxFpTvOB+e2aHOs72
Ow9MLM7Wugdm53/OoeO2Tc9//h23Ou3TSvNlN/3GTz/lpu93Dlb13l2t5ZWFG56/fceO4z9gvr6rzdf32Yd/b/ZZj1l6o7a+x934
5uYvr7zw3ebr22m+vl9b+uET40/7nR/Q1nf82oUP177jW2bN17fLfH3XPfMrf/Wbj/zk92jr27v7x+75hj994Z+JjAZF/Wv/8qlW
ezbbwdGvqE7sd6lTyw3vSzI4mva56dM4K3BW4KwwKKocmpCvu03ItYVuQv56ZJ2d+lLn2uqa2Ur7cal3qdYaj4u9S7bUcmzxLpdm
w6yccmwznvi+Ipth/mFkLzsu9nm0zkarcfngcq21G5cOLttSy7F1cMm0HaYlleNNy1WFbj3+kZsWblpoQYp50/J5twl5aqGbkH8a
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
ky+klcs20nXHdNbXYXL4dVhGToeSD/5tKIMNqzTJU+2U5uUDRgPlumivRLcaOI2Cu4BOfpTcvYnrUjBfHmk3m848DQmyWBVp4uKQ
evGovoenVOZzx/21vNReVU6dOA/hX+a3PMf8E2dhet6Zxn3KRtRwZ3qY6U4q2pwNnvJB9k35YJL8pW8NSRec0zQ24cnxs95WGX/K
HVGgs0IGXWmRLgRsXRlt7tvvrVOdnw1rzx8VmDPaaprREItG3/RS7bnlhUZ7rpeta2hSyMeG/TiVrEshw2CP0a/TT6s5Vu8792yu
cuA25hYjt5iPH3jUt3laJcBKutgrQy4A0smWJcwSiWq70G5W66FpyKxPt5U8rKHZ1XrbnGyiLXcppnENZP+KVwU3e2fyNEkc+5iw
eptxYj+DChOxZG1FN/RwMKs3dtPybfbetpvs76TH0JBA8zuI9E6MVruxeCzb+l/EaQCeMHCqs3MK1S8vVNJB1Td0spn0CeXcbhLH
UnhOwX0QPLRIROwpF6IXf/x1Jeknjfd8VQo+og1W+gES3AOKtO5XZdbbKu1PEas33G63iv0psIyz3sgcn12ZstQUWUibJ21NCj1u
OntzymMlm1LI97F8vN1qLXRmaohymeG9qbZU3ZPet1vqe0h4Ixw+106CrNGxntsNdRUV4y477rTPciQuiCPeJGzqe16871pmk+i8
MTDQO/xRWv2MeLixoB5+mTGaw3LcrNurDHclnZbDcB9c2HfR2F6Y1+c0UJNuLLTUuWq13blNUTkbVhdX6jmOIdmyePVlcFbDJzMn
1X+1IfYLOkPsTv1wpu5R0zgcC5t5JcbSJqwurWZ1aXWrS7vU6tK2mE3qk9Q3EXqmibHZG6wWwiVWl3aBtXzp96We16x7D5Ywr9kF
fbM/mV0zG84csbXvWr8zJ0vMNM9jti75a95LfmllsWOmi016IWx3vr2E18NRrsprMS8o7Nx/XNSXs3W207sYKUVOtwtheLvQdTao
64y1ZRsZDjIYPmJUzNplYj7PBEXuFbzQc2CZjDls9kzW2Mn6k7qZJJbxJa1NFUXaVDEqpZqym6gzW1xn2ri+O9uLnCu8VWceOfW2
kT9h62CXbzYVSxSpYqWwqYkKtlxbm3n7Esu3eV/2oafdCHS3Nu5dRs32rAI181kFEndNW5yFPLFfLHRS9oh3B/qI8myjfaJTrUNH
lGWGo9fx13WFT+4Oa3MXymh9AFcETDEyY2/KWDu9xiYOnxzMLEXKuBDqGS6So872Tri0rxK3nTNgSjMTpJi7s5bjcMJUWR6znE5h
vDy0j1wk7CO3uaLwhxjzuSeO5a3J59YllmWpmPeE0ubNwGmTOWTWpg0f1o2U4s1eCn0eG/umAD3ZCJpMN88ZtuzMjpBiZuX8kmdu
sHQ+iH6rUcvwVmMs9rq29q3rmHoSsjGKz19E68PPLLg8Hr+w9+itib/gTHNeLdWoShXRqJz+8LXI4Ko+cfqvPLNqTVu69citjzn7
y8rMvfC6P3HZeYZv2LG+ze8UZ22cRr99aKtnZNXBubyWirRzcnR6sDoZMrIxqawL3tho3k7DaVKiloDZAxmqIT/abmh7N8hFc6FQ
k50sdL88s9BY6naibNHfXTreWmmZGutPqaQdzloGPFp9HzgerfPNni52D6mULuDsr0nmkzRhY9HSgCXOmZ1N0tnEucpCNtNm9tFw
85Ktrv+Q3q9+w6MzQmEzf7TdvrWwojJe01jC7kKfU5JRdgybGxheFBf3dSN07hyWV+ePrmrntc2i74OZzttjYrZ9xuAcqe5SFxpR
HheP8VRrzAd9o4Q7JdS1lZodfrW1aiuIWuwgoq4p2+ei00qqVsjcthncfiW/AIhcmnZTZoeMJdsdtwlZUdRDRsY+ZOymuQxruvOx
IiZ++jr5Mywh+1k/9TQWT87NJ5w7dWqz6N51qX66uU6YqjvNOZ9dveOaXbt3TV3gfqzOF3MrZzofqofL9jnv3dZ56wXdhblnrGfN
Lc421MiLmBwXd6i7q+WpTkUbF7c4T6DJ2npxa8Pp1xVOPM/1GH+XF1unDjtdh+vE3fMttROnxQsbywfU9URz9vlL6ic1MTerFuVc
7o2pcaCnOvdWKr/G8e7f+/767NmzQvS2/drk235J+LbrfqLm/Bl1vAVs+ZS6KmwcG1tbgIi5YJnWgmtpLXgsrQWvS2vB42kteH1a
C66nteCJtBY8mdaCp9Ja8HRaCz4vrQVvSGvBG9Na8Ka0Fnx+Wgu+IK0FX5jWgjenteAtaS34orQWvDWtBV9ssuBhFzN/q1/MXLsz
8cWM0Uo/213puFrpnmt32V+n+tKS8mSrAd5ZMTbeeX3aeUzXfX3fF9T6ne1a527Xy93t+sK57dq54+o9FrdrvdjXaLeb885Kx92V
vtRd6ZfOrXTX1TvSLQzZK4x1PoUxHlgY1+zcnVZhrA8sjN27ro+40nHVtzTfaq/rrGRM7GvO6mtou2v4e30N16exhn84t4Zrd+yK
F8P6/jXU3TW8eCAGtYbr01iDFsPVO/xbhXVqNy43nUnQAlemvnOPsmv07XnnQQh9jQcHY7r66h3Jb6ou11rVveGtqrqLbaubnoDb
wTgLkTYWUrOxkDEbC1lnYyHjNhay3sZC6jYWMmFjIZM2FjJlYyHTNhZyno2FbLCxkI02FrLJxkLOt7GQC2ws5EIbC9lsYyFbbCzk
IhsL2WpjIRfbWMglNhZyqY2FXDasQ9R76v6XtVP3zut327lSlOtdj43srH1K3H18df5Es72vdVrfhJcMXq/svP7aXDbhH/VNuC6X
TfintU245vo9djrV1dI6v/CZ9FrVmpPKHrG0urB0Qk9MHWswJuQOOHidoV34+n1GPfA+49o9V0ersn07SFnB7lHpy5ePNtu3KLOv
M6ilXe3e3jGO6OtvDtxcqfVfm/36v6iv/7rs1/+v+vr3ZL/+vv1/ffbr/7K2/p07sl//V/T1X539+v9NX//O7Nf/7/r6d2W//v/Q
139N9uv/qr7+HNq//9TXn0P79zV9/Tm0f/+lrz+H9u/r+vpzaP/+W1v/rhzav0f09efQ/p3V1n9dhuV/dPD64/prdqXT699b57GB
dapDbo/lC+Qx3wvkicCO0z27rtmZ6SYc9NuEXWn0rHrX+A/6Gq/JYo1rt0J7du/K5oZwIvCGUG3CtblsQl8pXJfLJqzdEO65dke8
y4yp9eHDk30PrLTnVpxt7uSB8h2dnHQGnY6pp1k6jsdJ0Xkexrmv7CxvpXl65ZuEeup0m7OAba2j2w6rarm87UlHW+1tjdnGNvWk
1LbGalvNGPUNy9uaZ9RHrcX5M9+47VRzXmUKana+43y185Urt/mvYdiAa8kjEoMRicBBjUhfZu8XNyJ1HN+pHKl3LKrsAyq3VXO2
M+TSa6wvUGflboq2fb0MbXpzca/bXHxeby5201xUobkgIiIq6EnKt01bH7FN+2etTbt2D20ax8vIX9SxQ0t2nTZm2KbN+FynXXt9
8jat4rWL8KsYfqKri5nBq4vrdu3k6oKrCyIiIiJKreF96eAl0HW7dtHwclonfJqLwOai7zotrYeZJoJMhjt37L46mwHvyaABb7UJ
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
"""

here = os.path.dirname(os.path.abspath(__file__))
target = os.path.join(here, "Terminal.mcpack")
with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as zf:
    for name, content in FILES.items():
        zf.writestr(name, content.encode("utf-8"))
    for name, b in BINARY.items():
        zf.writestr(name, zlib.decompress(base64.b64decode("".join(b.split()))))

print("SUCCESS: Terminal.mcpack created!")
print("Location:", target)
print("Files packed:", len(FILES) + len(BINARY))
print("Next: double-click it, then turn on 'Terminal Pack' under Behavior Packs for your world.")
