"""
Terminal Pack v2.2 builder.

Run it with:   python build_pack.py
It writes Terminal.mcpack next to this file. Double-click the .mcpack to import it,
then activate "Terminal Pack" as a BEHAVIOR PACK on your world.

Before importing v2: delete the old Terminal Pack from the world (World > Behavior Packs)
and from Storage > Behavior Packs, so Minecraft does not keep using the old copy.

All pack files live in the FILES dictionary below, so you can edit them here and rebuild.
"""
import os
import zipfile

FILES = {}
FILES['manifest.json'] = r"""{
  "format_version": 2,
  "header": {
    "name": "Terminal Pack",
    "description": "Custom In-Game Terminal System v2",
    "uuid": "777a7890-e89b-12d3-a456-426614177777",
    "version": [2, 2, 0],
    "min_engine_version": [1, 21, 0]
  },
  "modules": [
    { "type": "data", "uuid": "888a0123-e89b-12d3-a456-426614178888", "version": [2, 2, 0] },
    { "type": "script", "language": "javascript", "uuid": "999a4567-e89b-12d3-a456-426614179999", "entry": "scripts/main.js", "version": [2, 2, 0] }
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
FILES['functions/enchant_all.mcfunction'] = r"""# enchant_all: enchants the HELD item of every player whose auto-enchant toggle is on.   /function enchant_all
# Works from the Terminal toggles (player tags) AND from the old scoreboards enchant_toggle / enchant_alt_toggle.
# Main chain = List 2, then List 3, then List 1.  Alt set = List 2 only.  Conflicting enchants fail harmlessly.
execute as @a[tag=term_ench_main,tag=!term_ench_alt] run enchant @s mending 1
execute as @a[tag=term_ench_main,tag=!term_ench_alt] run enchant @s silk_touch 1
execute as @a[tag=term_ench_main,tag=!term_ench_alt] run enchant @s riptide 3
execute as @a[tag=term_ench_main,tag=!term_ench_alt] run enchant @s fire_protection 4
execute as @a[tag=term_ench_main,tag=!term_ench_alt] run enchant @s blast_protection 4
execute as @a[tag=term_ench_main,tag=!term_ench_alt] run enchant @s projectile_protection 4
execute as @a[tag=term_ench_main,tag=!term_ench_alt] run enchant @s breach 4
execute as @a[tag=term_ench_main,tag=!term_ench_alt] run enchant @s frost_walker 2
execute as @a[tag=term_ench_main,tag=!term_ench_alt] run enchant @s smite 5
execute as @a[tag=term_ench_main,tag=!term_ench_alt] run enchant @s bane_of_arthropods 5
execute as @a[tag=term_ench_main,tag=!term_ench_alt] run enchant @s unbreaking 3
execute as @a[tag=term_ench_main,tag=!term_ench_alt] run enchant @s sharpness 5
execute as @a[tag=term_ench_main,tag=!term_ench_alt] run enchant @s protection 4
execute as @a[tag=term_ench_main,tag=!term_ench_alt] run enchant @s fortune 3
execute as @a[tag=term_ench_main,tag=!term_ench_alt] run enchant @s infinity 1
execute as @a[tag=term_ench_main,tag=!term_ench_alt] run enchant @s depth_strider 3
execute as @a[tag=term_ench_main,tag=!term_ench_alt] run enchant @s loyalty 3
execute as @a[tag=term_ench_main,tag=!term_ench_alt] run enchant @s channeling 1
execute as @a[tag=term_ench_main,tag=!term_ench_alt] run enchant @s density 5
execute as @a[tag=term_ench_main,tag=!term_ench_alt] run enchant @s efficiency 5
execute as @a[tag=term_ench_main,tag=!term_ench_alt] run enchant @s looting 3
execute as @a[tag=term_ench_main,tag=!term_ench_alt] run enchant @s fire_aspect 2
execute as @a[tag=term_ench_main,tag=!term_ench_alt] run enchant @s knockback 2
execute as @a[tag=term_ench_main,tag=!term_ench_alt] run enchant @s power 5
execute as @a[tag=term_ench_main,tag=!term_ench_alt] run enchant @s flame 1
execute as @a[tag=term_ench_main,tag=!term_ench_alt] run enchant @s punch 2
execute as @a[tag=term_ench_main,tag=!term_ench_alt] run enchant @s quick_charge 3
execute as @a[tag=term_ench_main,tag=!term_ench_alt] run enchant @s multishot 1
execute as @a[tag=term_ench_main,tag=!term_ench_alt] run enchant @s piercing 4
execute as @a[tag=term_ench_main,tag=!term_ench_alt] run enchant @s impaling 5
execute as @a[tag=term_ench_main,tag=!term_ench_alt] run enchant @s wind_burst 3
execute as @a[tag=term_ench_main,tag=!term_ench_alt] run enchant @s luck_of_the_sea 3
execute as @a[tag=term_ench_main,tag=!term_ench_alt] run enchant @s lure 3
execute as @a[tag=term_ench_main,tag=!term_ench_alt] run enchant @s respiration 3
execute as @a[tag=term_ench_main,tag=!term_ench_alt] run enchant @s aqua_affinity 1
execute as @a[tag=term_ench_main,tag=!term_ench_alt] run enchant @s feather_falling 4
execute as @a[tag=term_ench_main,tag=!term_ench_alt] run enchant @s swift_sneak 3
execute as @a[tag=term_ench_main,tag=!term_ench_alt] run enchant @s soul_speed 3
execute as @a[tag=term_ench_main,tag=!term_ench_alt] run enchant @s thorns 3
execute as @a[tag=term_ench_alt] run enchant @s mending 1
execute as @a[tag=term_ench_alt] run enchant @s silk_touch 1
execute as @a[tag=term_ench_alt] run enchant @s riptide 3
execute as @a[tag=term_ench_alt] run enchant @s fire_protection 4
execute as @a[tag=term_ench_alt] run enchant @s blast_protection 4
execute as @a[tag=term_ench_alt] run enchant @s projectile_protection 4
execute as @a[tag=term_ench_alt] run enchant @s breach 4
execute as @a[tag=term_ench_alt] run enchant @s frost_walker 2
execute as @a[tag=term_ench_alt] run enchant @s smite 5
execute as @a[tag=term_ench_alt,tag=term_ench_l3] run enchant @s bane_of_arthropods 5
execute as @a[tag=term_ench_l3,tag=!term_ench_main,tag=!term_ench_alt] run enchant @s bane_of_arthropods 5
execute as @a[scores={enchant_toggle=1},tag=!term_ench_main] run enchant @s mending 1
execute as @a[scores={enchant_toggle=1},tag=!term_ench_main] run enchant @s silk_touch 1
execute as @a[scores={enchant_toggle=1},tag=!term_ench_main] run enchant @s riptide 3
execute as @a[scores={enchant_toggle=1},tag=!term_ench_main] run enchant @s fire_protection 4
execute as @a[scores={enchant_toggle=1},tag=!term_ench_main] run enchant @s blast_protection 4
execute as @a[scores={enchant_toggle=1},tag=!term_ench_main] run enchant @s projectile_protection 4
execute as @a[scores={enchant_toggle=1},tag=!term_ench_main] run enchant @s breach 4
execute as @a[scores={enchant_toggle=1},tag=!term_ench_main] run enchant @s frost_walker 2
execute as @a[scores={enchant_toggle=1},tag=!term_ench_main] run enchant @s smite 5
execute as @a[scores={enchant_toggle=1},tag=!term_ench_main] run enchant @s bane_of_arthropods 5
execute as @a[scores={enchant_toggle=1},tag=!term_ench_main] run enchant @s unbreaking 3
execute as @a[scores={enchant_toggle=1},tag=!term_ench_main] run enchant @s sharpness 5
execute as @a[scores={enchant_toggle=1},tag=!term_ench_main] run enchant @s protection 4
execute as @a[scores={enchant_toggle=1},tag=!term_ench_main] run enchant @s fortune 3
execute as @a[scores={enchant_toggle=1},tag=!term_ench_main] run enchant @s infinity 1
execute as @a[scores={enchant_toggle=1},tag=!term_ench_main] run enchant @s depth_strider 3
execute as @a[scores={enchant_toggle=1},tag=!term_ench_main] run enchant @s loyalty 3
execute as @a[scores={enchant_toggle=1},tag=!term_ench_main] run enchant @s channeling 1
execute as @a[scores={enchant_toggle=1},tag=!term_ench_main] run enchant @s density 5
execute as @a[scores={enchant_toggle=1},tag=!term_ench_main] run enchant @s efficiency 5
execute as @a[scores={enchant_toggle=1},tag=!term_ench_main] run enchant @s looting 3
execute as @a[scores={enchant_toggle=1},tag=!term_ench_main] run enchant @s fire_aspect 2
execute as @a[scores={enchant_toggle=1},tag=!term_ench_main] run enchant @s knockback 2
execute as @a[scores={enchant_toggle=1},tag=!term_ench_main] run enchant @s power 5
execute as @a[scores={enchant_toggle=1},tag=!term_ench_main] run enchant @s flame 1
execute as @a[scores={enchant_toggle=1},tag=!term_ench_main] run enchant @s punch 2
execute as @a[scores={enchant_toggle=1},tag=!term_ench_main] run enchant @s quick_charge 3
execute as @a[scores={enchant_toggle=1},tag=!term_ench_main] run enchant @s multishot 1
execute as @a[scores={enchant_toggle=1},tag=!term_ench_main] run enchant @s piercing 4
execute as @a[scores={enchant_toggle=1},tag=!term_ench_main] run enchant @s impaling 5
execute as @a[scores={enchant_toggle=1},tag=!term_ench_main] run enchant @s wind_burst 3
execute as @a[scores={enchant_toggle=1},tag=!term_ench_main] run enchant @s luck_of_the_sea 3
execute as @a[scores={enchant_toggle=1},tag=!term_ench_main] run enchant @s lure 3
execute as @a[scores={enchant_toggle=1},tag=!term_ench_main] run enchant @s respiration 3
execute as @a[scores={enchant_toggle=1},tag=!term_ench_main] run enchant @s aqua_affinity 1
execute as @a[scores={enchant_toggle=1},tag=!term_ench_main] run enchant @s feather_falling 4
execute as @a[scores={enchant_toggle=1},tag=!term_ench_main] run enchant @s swift_sneak 3
execute as @a[scores={enchant_toggle=1},tag=!term_ench_main] run enchant @s soul_speed 3
execute as @a[scores={enchant_toggle=1},tag=!term_ench_main] run enchant @s thorns 3
execute as @a[scores={enchant_alt_toggle=1},tag=!term_ench_alt] run enchant @s mending 1
execute as @a[scores={enchant_alt_toggle=1},tag=!term_ench_alt] run enchant @s silk_touch 1
execute as @a[scores={enchant_alt_toggle=1},tag=!term_ench_alt] run enchant @s riptide 3
execute as @a[scores={enchant_alt_toggle=1},tag=!term_ench_alt] run enchant @s fire_protection 4
execute as @a[scores={enchant_alt_toggle=1},tag=!term_ench_alt] run enchant @s blast_protection 4
execute as @a[scores={enchant_alt_toggle=1},tag=!term_ench_alt] run enchant @s projectile_protection 4
execute as @a[scores={enchant_alt_toggle=1},tag=!term_ench_alt] run enchant @s breach 4
execute as @a[scores={enchant_alt_toggle=1},tag=!term_ench_alt] run enchant @s frost_walker 2
execute as @a[scores={enchant_alt_toggle=1},tag=!term_ench_alt] run enchant @s smite 5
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
import { st, itemIds, blockIds, giveEntries, short, notify, say, setHeld, heldItem, mc } from "./lib.js";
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
  label: () => "§6Delivery: " + (st.deliver === "chests" ? "CHESTS beside you" : "Inventory (overflow drops)") + " §7(tap to switch)",
  action: (p, back) => { st.deliver = st.deliver === "chests" ? "inv" : "chests"; back(); },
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
function inventoryOf(p) {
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

function equipItem(p, slot, item) {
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

function toInventory(p, stacks) {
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
  const useChests = opts.chests !== undefined ? opts.chests : st.deliver === "chests";
  const r = useChests ? toChests(p, stacks) : toInventory(p, stacks);
  let msg = "§a[OK] §f" + stacks.length + " stacks";
  if (enchanted) msg += " (" + enchanted + " enchanted" + (equipped ? ", " + equipped + " equipped" : "") + ")";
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
FILES['scripts/main.js'] = r"""// Terminal v2 - entry point. Right-click the Terminal item (craft: 1 dirt) to open the hub.
// Fallback if the item ever misbehaves: type  /scriptevent terminal:open
import { targetLabel, world, system, st, isAuthorized, say, fail, runPlain, heldItem, heldSlot, giveEntries, OWNER, ACCESS_TAG } from "./lib.js";
import { M, P, A, openMenu, openTargetPicker } from "./forms.js";
import {
  gamemodeMenu, teleportMenu, effectsMenu, enchantMenu, xpMenu, healthMenu, inventoryMenu, spawnMenu, activeEnchantLists,
} from "./s_player.js";
import {
  timeMenu, weatherMenu, difficultyMenu, gamerulesMenu, locateMenu, tickingMenu, structureMenu, fogMenu, borderMenu, loadBorder,
} from "./s_world.js";
import { itemsMenu } from "./s_items.js";
import { summonMenu, killMenu, entityToolsMenu } from "./s_entities.js";
import { buildMenu, mediaMenu } from "./s_build.js";
import { ghostMenu } from "./s_ghost.js";
import { searchNode, favoritesMenu } from "./search.js";
import { startLoop, onJoin, rescue, ghostOff, getSession } from "./sessions.js";
import { silentClear, getProp } from "./lib.js";
import { adminMenu, scoreboardMenu, executeMenu, otherMenu, infoMenu } from "./s_admin.js";

let ROOT = null;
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
      searchNode(() => ROOT),
      favoritesMenu(() => ROOT),
      P((p) => "§fRepeat last action" + (st.last ? " §7(" + String(st.last.label).slice(0, 28) + ")" : ""), (ctx) => {
        if (st.last) st.last.replay(ctx.player);
      }, { noRemember: true, noIndex: true }),
      M("§aPlayer  §7(gamemode, tp, effects, enchants, xp...)", [gamemodeMenu(), ghostMenu(), teleportMenu(), effectsMenu(), enchantMenu(), xpMenu(), healthMenu(), inventoryMenu(), spawnMenu()], { title: "Player", perPlayer: true }),
      M("§6World  §7(time, weather, rules, locate...)", [timeMenu(), weatherMenu(), difficultyMenu(), gamerulesMenu(), locateMenu(), tickingMenu(), structureMenu(), fogMenu(), borderMenu()], { title: "World" }),
      Object.assign(itemsMenu(), { perPlayer: true }),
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
      return; // silent: other players get no message and no hint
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

console.warn("[Terminal] v2.2 loaded. Owner: " + OWNER + ", access tag: " + ACCESS_TAG);
"""
FILES['scripts/s_admin.js'] = r"""// Terminal - Admin category: operator tools, scoreboard, execute builder, raw console, other commands, info, settings, diagnostics.
import { COMMAND_REF } from "./data.js";
import {
  mc, world, system, st, say, notify, exec, runPlain, setSilent, errText, heldItem, heldSlot, itemIds, blockIds, entityIds, getProp, setProp,
  resolvePlayers, tryCmd, modeOf, ACCESS_TAG, OWNER, giveEntries, setOperator,
} from "./lib.js";
import { M, P, C, T, A, tgt, ent, txt, num, dd, tog, pick, pos } from "./forms.js";

const TAGS = ["term_ench_main", "term_ench_alt", "term_ench_l3"];

export function adminMenu() {
  return M("§5OP, Permissions & Server", [
    P("OP myself (checks it really worked)", (c) => { const r = setOperator(c.player, true); say(c.player, (r.ok ? "§a" : "§c") + "[Terminal] " + r.note); }, { noRemember: true }),
    P("DEOP myself", (c) => { const r = setOperator(c.player, false); say(c.player, (r.ok ? "§a" : "§c") + "[Terminal] " + r.note); }, { noRemember: true }),
    P("Am I an operator?", (c) => { let v; try { v = c.player.isOp(); } catch (e) { v = undefined; } say(c.player, "§e[Terminal] " + (v === undefined ? "This game version cannot report operator status." : v ? "Yes, you are an operator." : "No, you are not an operator.")); }, { noRemember: true }),
    T("OP / DEOP (any player)", [tgt("t", "Player(s)"), dd("act", "Action", ["op", "deop"])], null, {
      run: (v, c) => {
        const ps = resolvePlayers(c.player, v.t);
        if (!ps) { exec(c.player, `${v.act} ${v.t}`, { label: v.act }); return; }
        for (const x of ps) { const r = setOperator(x, v.act === "op"); say(c.player, (r.ok ? "§a" : "§c") + "[Terminal] " + x.name + ": " + r.note); }
      },
    }),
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
      return `Fly to a destination and stay within ${c.radius} blocks for ${c.dwell}s to end Ghost Mode (and spectator). Height does not matter unless you turn on "match height". Passing by, or starting nearby, does nothing until you have left and come back.\n\nWith none saved, the world spawn is used so you can never get stuck.\n\nActive now:\n` +
        destinations(p).map((d) => `- ${d.n || "spot"}: ${r1(d.x)}, ${r1(d.z)} (${d.d})${d.src === "fallback" ? "  [could not read the real world spawn - using 0,0]" : ""}${d.matchY ? " height " + r1(d.y) : ""}`).join("\n");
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
          tog("matchY", "Also match height (otherwise only x and z matter)", false),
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
        T(`Arrival radius: ${c.radius} blocks`, [num("r", "Radius in blocks", c.radius, { min: 1, max: 500 })], null, {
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
function goWP(p, w) {
  st.back = snap(p);
  try { p.teleport({ x: w.x, y: w.y, z: w.z }, { dimension: world.getDimension(w.d) }); } catch (e) {
    runPlain(p, `execute in ${sd(w.d)} run tp @s ${w.x} ${w.y} ${w.z}`);
  }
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
const TAG = { main: "term_ench_main", alt: "term_ench_alt", l3: "term_ench_l3" };
// keep the scoreboards used by /function enchant_all in step with the tags
export function syncBoards(p) {
  for (const o of ["enchant_toggle", "enchant_alt_toggle"]) runPlain(p, "scoreboard objectives add " + o + " dummy");
  runPlain(p, "scoreboard players set @s enchant_toggle " + (p.hasTag(TAG.main) ? 1 : 0));
  runPlain(p, "scoreboard players set @s enchant_alt_toggle " + (p.hasTag(TAG.alt) ? 1 : 0));
}
const ec = (list) => list.map(([id, lvl]) => `enchant @s ${id} ${lvl}`);
const toggleTag = (p, tag, label) => {
  let on;
  if (p.hasTag(tag)) { p.removeTag(tag); on = false; } else { p.addTag(tag); on = true; }
  syncBoards(p);
  notify(p, (on ? "§a[Terminal] " + label + " ACTIVATED" : "§c[Terminal] " + label + " DEACTIVATED"));
};
// Main chain = List 2, then List 3, then List 1 (all back to back, so mending etc. land first).
// The Alt toggle is a different option: List 2 only, and nothing that would contradict it.
export function activeEnchantLists(p) {
  const out = [];
  if (p.hasTag(TAG.alt)) {
    out.push(LIST2);
    if (p.hasTag(TAG.l3)) out.push(LIST3);
    return out;
  }
  if (p.hasTag(TAG.main)) return [LIST2, LIST3, LIST1];
  if (p.hasTag(TAG.l3)) out.push(LIST3);
  return out;
}
const ALL_ENCH_ORDER = () => [...LIST3, ...LIST2, ...LIST1, ...ENCHANTS.filter(([id]) => !["binding", "vanishing"].includes(id)).filter(([id]) => ![...LIST1, ...LIST2, ...LIST3].some(([x]) => x === id))];

const subj = (p) => { const t = targetsOf(p); return t[0] || p; };
export function enchantMenu() {
  const state = (p, tag) => (p.hasTag(tag) ? "§aON" : "§7off");
  const sets = Object.keys(SETS).map((k) => P("Held item: " + k.replace(/_/g, " "), () => ec(SETS[k]), { opt: true }));
  return M("§bAuto-Enchanter & Enchants", [
    P((p) => `§2Auto-enchant held item: Main Chain (Lists 2 > 3 > 1)  [${state(subj(p), TAG.main)}§2]`, (c) => { toggleTag(c.player, TAG.main, "Main Chain"); }, { stay: true, noRemember: true, key: "ench_main" }),
    P((p) => `§6Auto-enchant held item: Alt Set (List 2 only)  [${state(subj(p), TAG.alt)}§6]`, (c) => { toggleTag(c.player, TAG.alt, "Alt Set"); }, { stay: true, noRemember: true, key: "ench_alt" }),
    P((p) => `§eAuto-enchant held item: List 3 (Bane)  [${state(subj(p), TAG.l3)}§e]`, (c) => { toggleTag(c.player, TAG.l3, "List 3"); }, { stay: true, noRemember: true, key: "ench_l3" }),
    P("Enchant held item NOW: Main Chain (Lists 2 > 3 > 1)", () => [...ec(LIST2), ...ec(LIST3), ...ec(LIST1)], { opt: true }),
    P("Enchant held item NOW: List 1 only", () => ec(LIST1), { opt: true }),
    P("Enchant held item of EVERY player with a toggle on (enchant_all)", (c) => {
      let n = 0;
      for (const pl of world.getPlayers()) {
        const ls = activeEnchantLists(pl);
        if (!ls.length || !heldItem(pl)) continue;
        for (const l of ls) for (const [id, lvl] of l) runPlain(pl, `enchant @s ${id} ${lvl}`);
        n++;
      }
      runPlain(c.player, "function enchant_all"); // the .mcfunction does the same for tags/scoreboards; harmless if it fails
      notify(c.player, `§a[OK] §fenchanted the held item of ${n} player(s) with a toggle on`);
    }, { noTarget: true, noRemember: true }),
    C("Run only the /function enchant_all file", "function enchant_all", { noTarget: true, feedback: true }),
    P("Enchant held item NOW: Alt Set (List 2 only)", () => ec(LIST2), { opt: true }),
    P("Enchant held item NOW: List 3", () => ec(LIST3), { opt: true }),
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
  const dy = d.matchY && d.y !== null && d.y !== undefined ? l.y - d.y : 0;
  return Math.sqrt(dx * dx + dz * dz + dy * dy);
}
export function nearest(p) {
  const dim = short(p.dimension.id);
  let best = null;
  for (const d of destinations(p)) {
    if (d.d && d.d !== dim) continue;
    const dist = distTo(p, d);
    if (!best || dist < best.dist) best = { d, dist };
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
  if (!n || n.dist > c.radius) { t.armed = true; t.inSince = 0; return null; }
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

here = os.path.dirname(os.path.abspath(__file__))
target = os.path.join(here, "Terminal.mcpack")
with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as zf:
    for name, content in FILES.items():
        zf.writestr(name, content.encode("utf-8"))

print("SUCCESS: Terminal.mcpack created!")
print("Location:", target)
print("Files packed:", len(FILES))
print("Next: double-click it, then turn on 'Terminal Pack' under Behavior Packs for your world.")
