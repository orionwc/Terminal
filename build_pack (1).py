import json
import zipfile
import os

manifest = {
  "format_version": 2,
  "header": {
    "name": "Terminal Pack",
    "description": "Custom In-Game Terminal System",
    "uuid": "777a7890-e89b-12d3-a456-426614177777",
    "version": [1, 0, 0],
    "min_engine_version": [1, 20, 0]
  },
  "modules": [
    { "type": "data", "uuid": "888a0123-e89b-12d3-a456-426614178888", "version": [1, 0, 0] },
    { "type": "script", "language": "javascript", "uuid": "999a4567-e89b-12d3-a456-426614179999", "entry": "scripts/main.js", "version": [1, 0, 0] }
  ],
  "dependencies": [
    { "module_name": "@minecraft/server", "version": "1.10.0" },
    { "module_name": "@minecraft/server-ui", "version": "1.3.0" }
  ]
}

terminal_item = {
  "format_version": "1.20.50",
  "minecraft:item": {
    "description": { "identifier": "custom:terminal", "menu_category": { "category": "items" } },
    "components": {
      "minecraft:display_name": { "value": "§bTerminal" },
      "minecraft:icon": { "texture": "command_block" },
      "minecraft:max_stack_size": 1,
      "minecraft:hand_equipped": True
    }
  }
}

dirt_recipe = {
  "format_version": "1.12.0",
  "minecraft:recipe_shapeless": {
    "description": { "identifier": "custom:dirt_to_terminal" },
    "tags": [ "crafting_table", "crafting_tags" ],
    "ingredients": [ { "item": "minecraft:dirt" } ],
    "result": { "item": "custom:terminal", "count": 1 }
  }
}

main_js_code = """import { world, system } from "@minecraft/server";
import { ActionFormData, ModalFormData } from "@minecraft/server-ui";

const AUTHORIZED_PLAYER = "magicaldroid";

world.afterEvents.worldInitialize.subscribe(() => {
  system.runTimeout(() => {
    world.sendMessage("§a[Terminal Engine] Script loaded successfully!");
  }, 40);
});

world.afterEvents.itemUse.subscribe((event) => {
  const player = event.sourceEntity;
  const item = event.itemStack;

  if (item.typeId === "custom:terminal") {
    if (player.name.toLowerCase() !== AUTHORIZED_PLAYER.toLowerCase()) {
      player.sendMessage("§cAccess Denied: Terminal locked to magicaldroid.");
      return;
    }

    try {
      world.getDimension("overworld").runCommandAsync("gamerule commandblockoutput false");
    } catch (e) {}

    showMainMenu(player);
  }
});

function showMainMenu(player) {
  const form = new ActionFormData()
    .title("§1Terminal")
    .body("Master System Control Hub:")
    .button("§bAuto-Enchanter & Custom Enchants")
    .button("§aGamemode Switcher")
    .button("§eTeleportation Engine (TP)")
    .button("§cMega Kits & Item Giver")
    .button("§6Time & Weather Control")
    .button("§dUltimate Effects Suite")
    .button("§4Kill & Entity Utility")
    .button("§3XP & Level Manager")
    .button("§5OP & Server Rules")
    .button("§gSetblock & Fill Builder")
    .button("§pSummon, Title, Sound & Locate")
    .button("§9Promotions / Socials");

  form.show(player).then((response) => {
    if (response.canceled) return;
    switch (response.selection) {
      case 0: showEnchantMenu(player); break;
      case 1: showGamemodeMenu(player); break;
      case 2: showTeleportMenu(player); break;
      case 3: showKitsMenu(player); break;
      case 4: showEnvironmentMenu(player); break;
      case 5: showEffectsMenu(player); break;
      case 6: showKillMenu(player); break;
      case 7: showXPMenu(player); break;
      case 8: showOpRulesMenu(player); break;
      case 9: showBuilderMenu(player); break;
      case 10: showUtilitiesMenu(player); break;
      case 11: showSocialsMenu(player); break;
    }
  });
}

function showEnchantMenu(player) {
  const form = new ActionFormData()
    .title("§bEnchanter Hub")
    .button("§2Toggle Main Chain (List 1)")
    .button("§6Toggle Alt Set (List 2)")
    .button("§eQuick Preset Enchantments")
    .button("§aCustom Enchant Command")
    .button("§c< Back to Main Menu");

  form.show(player).then((res) => {
    if (res.canceled) return;
    if (res.selection === 0) toggleScoreboard(player, "enchant_toggle", "Main Chain");
    if (res.selection === 1) toggleScoreboard(player, "enchant_alt_toggle", "Alt Set");
    if (res.selection === 2) showIndividualEnchants(player);
    if (res.selection === 3) {
      const modal = new ModalFormData()
        .title("Custom Enchant")
        .textField("Target Selector", "@s", "@s")
        .textField("Enchantment Name", "sharpness")
        .textField("Level", "5", "5");
      modal.show(player).then((mRes) => {
        if (mRes.canceled) return;
        const [target, enchant, lvl] = mRes.formValues;
        runCmd(player, `enchant ${target} ${enchant} ${lvl}`);
      });
    }
    if (res.selection === 4) showMainMenu(player);
  });
}

function showIndividualEnchants(player) {
  const form = new ActionFormData()
    .title("§3Quick Enchantments")
    .button("Mending I")
    .button("Silk Touch I")
    .button("Fortune III")
    .button("Sharpness V")
    .button("Smite V")
    .button("Breach IV")
    .button("Riptide III")
    .button("Infinity I")
    .button("Efficiency V")
    .button("Looting III")
    .button("§c< Back");

  const commands = [
    "enchant @s mending 1", "enchant @s silk_touch 1", "enchant @s fortune 3",
    "enchant @s sharpness 5", "enchant @s smite 5", "enchant @s breach 4",
    "enchant @s riptide 3", "enchant @s infinity 1", "enchant @s efficiency 5", "enchant @s looting 3"
  ];

  form.show(player).then((res) => {
    if (res.canceled) return;
    if (res.selection === 10) { showEnchantMenu(player); return; }
    runCmd(player, commands[res.selection]);
  });
}

function showGamemodeMenu(player) {
  const form = new ActionFormData()
    .title("§aGamemode Switcher")
    .button("Creative")
    .button("Survival")
    .button("Adventure")
    .button("Spectator (Timed)")
    .button("Custom Target Gamemode")
    .button("§c< Back");

  form.show(player).then((res) => {
    if (res.canceled) return;
    if (res.selection === 0) runCmd(player, "gamemode creative");
    if (res.selection === 1) runCmd(player, "gamemode survival");
    if (res.selection === 2) runCmd(player, "gamemode adventure");
    if (res.selection === 3) {
      const modal = new ModalFormData()
        .title("Timed Spectator")
        .textField("Duration in seconds", "60", "60");
      modal.show(player).then((mRes) => {
        if (mRes.canceled) return;
        const seconds = parseInt(mRes.formValues[0]) || 60;
        runCmd(player, "gamemode spectator");
        player.sendMessage(`§a[Terminal] Spectator active for ${seconds}s.`);
        system.runTimeout(() => {
          runCmd(player, "gamemode creative");
          player.sendMessage("§e[Terminal] Spectator expired. Returned to Creative.");
        }, seconds * 20);
      });
    }
    if (res.selection === 4) {
      const modal = new ModalFormData()
        .title("Custom Gamemode")
        .textField("Gamemode (c/s/a/sp)", "c")
        .textField("Target Player", "@s", "@s");
      modal.show(player).then((mRes) => {
        if (mRes.canceled) return;
        runCmd(player, `gamemode ${mRes.formValues[0]} ${mRes.formValues[1]}`);
      });
    }
    if (res.selection === 5) showMainMenu(player);
  });
}

function showTeleportMenu(player) {
  const form = new ActionFormData()
    .title("§eTeleportation")
    .button("TP to 0, 100, 0")
    .button("TP to World Spawn")
    .button("Custom Coordinates")
    .button("Teleport Player to Player")
    .button("§c< Back");

  form.show(player).then((res) => {
    if (res.canceled) return;
    if (res.selection === 0) runCmd(player, "tp @s 0 100 0");
    if (res.selection === 1) runCmd(player, "tp @s ~ 100 ~");
    if (res.selection === 2) {
      const coordForm = new ModalFormData()
        .title("Custom TP Coordinates")
        .textField("X Coordinate", "0")
        .textField("Y Coordinate", "100")
        .textField("Z Coordinate", "0");
      coordForm.show(player).then((cRes) => {
        if (cRes.canceled) return;
        const [x, y, z] = cRes.formValues;
        runCmd(player, `tp @s ${x} ${y} ${z}`);
      });
    }
    if (res.selection === 3) {
      const modal = new ModalFormData()
        .title("Player TP")
        .textField("Target (Who to move)", "@s")
        .textField("Destination (Player / Coords)", "0 100 0");
      modal.show(player).then((mRes) => {
        if (mRes.canceled) return;
        runCmd(player, `tp ${mRes.formValues[0]} ${mRes.formValues[1]}`);
      });
    }
    if (res.selection === 4) showMainMenu(player);
  });
}

function showKitsMenu(player) {
  const form = new ActionFormData()
    .title("§cKits & Item Giver")
    .button("Give God Kit (PvP Loadout)")
    .button("Give Riches Kit (Valuable Blocks)")
    .button("Give Admin Illegals")
    .button("Give Utility Gear Kit")
    .button("Custom Give Command")
    .button("§c< Back");

  form.show(player).then((res) => {
    if (res.canceled) return;
    if (res.selection === 0) {
      const items = [
        "netherite_sword 1", "mace 1", "netherite_pickaxe 1", "netherite_axe 1", "netherite_shovel 1", "netherite_hoe 1",
        "bow 1", "crossbow 1", "wind_charge 64", "trident 1", "netherite_helmet 1", "netherite_chestplate 1",
        "netherite_leggings 1", "netherite_boots 1", "totem_of_undying 64", "enchanted_golden_apple 64",
        "end_crystal 64", "obsidian 64", "ender_pearl 16"
      ];
      items.forEach(i => runCmd(player, `give @s ${i}`));
    }
    if (res.selection === 1) {
      const items = [
        "diamond_block 64", "netherite_block 64", "gold_block 64", "emerald_block 64",
        "iron_block 64", "lapis_block 64", "redstone_block 64", "coal_block 64",
        "amethyst_block 64", "copper_block 64", "enchanted_golden_apple 64"
      ];
      items.forEach(i => runCmd(player, `give @s ${i}`));
    }
    if (res.selection === 2) {
      const items = [
        "command_block 64", "repeating_command_block 64", "chain_command_block 64",
        "structure_block 64", "structure_void 64", "barrier 64", "allow 64", "deny 64", "light_block 64"
      ];
      items.forEach(i => runCmd(player, `give @s ${i}`));
    }
    if (res.selection === 3) {
      const items = [
        "elytra 1", "firework_rocket 64", "shulker_box 1", "anvil 64",
        "crafting_table 64", "ender_chest 64", "beacon 64"
      ];
      items.forEach(i => runCmd(player, `give @s ${i}`));
    }
    if (res.selection === 4) {
      const modal = new ModalFormData()
        .title("Custom Give")
        .textField("Target", "@s")
        .textField("Item Identifier", "diamond")
        .textField("Amount", "64");
      modal.show(player).then((mRes) => {
        if (mRes.canceled) return;
        runCmd(player, `give ${mRes.formValues[0]} ${mRes.formValues[1]} ${mRes.formValues[2]}`);
      });
    }
    if (res.selection === 5) showMainMenu(player);
  });
}

function showEnvironmentMenu(player) {
  const form = new ActionFormData()
    .title("§6Time & Weather")
    .button("Set Day")
    .button("Set Night")
    .button("Set Weather: Clear")
    .button("Set Weather: Thunder")
    .button("Custom Time Value")
    .button("§c< Back");

  form.show(player).then((res) => {
    if (res.canceled) return;
    if (res.selection === 0) runCmd(player, "time set day");
    if (res.selection === 1) runCmd(player, "time set night");
    if (res.selection === 2) runCmd(player, "weather clear");
    if (res.selection === 3) runCmd(player, "weather thunder");
    if (res.selection === 4) {
      const modal = new ModalFormData()
        .title("Custom Time")
        .textField("Time Value in Ticks (0-24000)", "6000");
      modal.show(player).then((mRes) => {
        if (mRes.canceled) return;
        runCmd(player, `time set ${mRes.formValues[0]}`);
      });
    }
    if (res.selection === 5) showMainMenu(player);
  });
}

function showEffectsMenu(player) {
  const form = new ActionFormData()
    .title("§dUltimate Effects Suite")
    .button("Give ALL Positive Effects (Max 255)")
    .button("Give Survival Boost (Level 2)")
    .button("Clear All Effects")
    .button("Curse Target Player (Bad Effects)")
    .button("Fun Preset: Gravity Defiance")
    .button("Custom Effect Command")
    .button("§c< Back");

  form.show(player).then((res) => {
    if (res.canceled) return;
    if (res.selection === 0) {
      const godEffects = [
        "resistance 99999 5 true", "strength 99999 255 true", "regeneration 99999 255 true",
        "health_boost 99999 255 true", "fire_resistance 99999 1 true", "water_breathing 99999 1 true",
        "night_vision 99999 1 true", "saturation 99999 255 true", "haste 99999 255 true",
        "conduit_power 99999 255 true", "hero_of_the_village 99999 255 true", "absorption 99999 255 true",
        "slow_falling 99999 1 true"
      ];
      godEffects.forEach(e => runCmd(player, `effect @s ${e}`));
    }
    if (res.selection === 1) {
      const survivalEffects = [
        "speed 99999 1 true", "haste 99999 1 true", "resistance 99999 1 true", "strength 99999 1 true"
      ];
      survivalEffects.forEach(e => runCmd(player, `effect @s ${e}`));
    }
    if (res.selection === 2) runCmd(player, "effect @s clear");
    if (res.selection === 3) {
      const modal = new ModalFormData()
        .title("Curse Player")
        .textField("Target Player Selector", "@a[name=!magicaldroid]");
      modal.show(player).then((mRes) => {
        if (mRes.canceled) return;
        const target = mRes.formValues[0];
        const badEffects = ["slowness 30 255 true", "blindness 30 255 true", "mining_fatigue 30 255 true", "nausea 30 255 true", "levitation 30 255 true"];
        badEffects.forEach(e => runCmd(player, `effect ${target} ${e}`));
      });
    }
    if (res.selection === 4) {
      runCmd(player, "effect @s levitation 10 5 true");
      runCmd(player, "effect @s slow_falling 20 1 true");
    }
    if (res.selection === 5) {
      const modal = new ModalFormData()
        .title("Custom Effect")
        .textField("Target", "@s")
        .textField("Effect Name", "strength")
        .textField("Duration (Seconds)", "60")
        .textField("Amplifier (0-255)", "255");
      modal.show(player).then((mRes) => {
        if (mRes.canceled) return;
        runCmd(player, `effect ${mRes.formValues[0]} ${mRes.formValues[1]} ${mRes.formValues[2]} ${mRes.formValues[3]} true`);
      });
    }
    if (res.selection === 6) showMainMenu(player);
  });
}

function showKillMenu(player) {
  const form = new ActionFormData()
    .title("§4Kill & Entity Utility")
    .button("Kill All Hostile Mobs")
    .button("Clear All Dropped Items")
    .button("Clear My Inventory")
    .button("Custom Target Kill Command")
    .button("§c< Back");

  form.show(player).then((res) => {
    if (res.canceled) return;
    if (res.selection === 0) runCmd(player, "kill @e[type=!player,family=monster]");
    if (res.selection === 1) runCmd(player, "kill @e[type=item]");
    if (res.selection === 2) runCmd(player, "clear @s");
    if (res.selection === 3) {
      const modal = new ModalFormData()
        .title("Custom Kill")
        .textField("Target Selector", "@e[type=zombie]");
      modal.show(player).then((mRes) => {
        if (mRes.canceled) return;
        runCmd(player, `kill ${mRes.formValues[0]}`);
      });
    }
    if (res.selection === 4) showMainMenu(player);
  });
}

function showXPMenu(player) {
  const form = new ActionFormData()
    .title("§3XP Manager")
    .button("Add 10 Levels")
    .button("Add 100 Levels")
    .button("Add 1000 Levels")
    .button("Custom XP Amount")
    .button("§c< Back");

  form.show(player).then((res) => {
    if (res.canceled) return;
    if (res.selection === 0) runCmd(player, "xp 10L @s");
    if (res.selection === 1) runCmd(player, "xp 100L @s");
    if (res.selection === 2) runCmd(player, "xp 1000L @s");
    if (res.selection === 3) {
      const modal = new ModalFormData()
        .title("Custom XP")
        .textField("Amount (Add 'L' for levels)", "50L")
        .textField("Target", "@s");
      modal.show(player).then((mRes) => {
        if (mRes.canceled) return;
        runCmd(player, `xp ${mRes.formValues[0]} ${mRes.formValues[1]}`);
      });
    }
    if (res.selection === 4) showMainMenu(player);
  });
}

function showOpRulesMenu(player) {
  const form = new ActionFormData()
    .title("§5OP & Server Rules")
    .button("OP Myself (MagicalDroid)")
    .button("Toggle Keep Inventory (ON)")
    .button("Toggle Mob Griefing (OFF)")
    .button("Set Difficulty")
    .button("Custom Gamerule Command")
    .button("§c< Back");

  form.show(player).then((res) => {
    if (res.canceled) return;
    if (res.selection === 0) runCmd(player, "op magicaldroid");
    if (res.selection === 1) runCmd(player, "gamerule keepinventory true");
    if (res.selection === 2) runCmd(player, "gamerule mobgriefing false");
    if (res.selection === 3) {
      const modal = new ModalFormData()
        .title("Set Difficulty")
        .textField("Difficulty (p/e/n/h)", "h");
      modal.show(player).then((mRes) => {
        if (mRes.canceled) return;
        runCmd(player, `difficulty ${mRes.formValues[0]}`);
      });
    }
    if (res.selection === 4) {
      const modal = new ModalFormData()
        .title("Custom Gamerule")
        .textField("Gamerule Name", "keepinventory")
        .textField("Value (true/false/number)", "true");
      modal.show(player).then((mRes) => {
        if (mRes.canceled) return;
        runCmd(player, `gamerule ${mRes.formValues[0]} ${mRes.formValues[1]}`);
      });
    }
    if (res.selection === 5) showMainMenu(player);
  });
}

function showBuilderMenu(player) {
  const form = new ActionFormData()
    .title("§gSetblock & Fill Builder")
    .button("Setblock Under Feet")
    .button("Custom Setblock Command")
    .button("Custom Fill Region Command")
    .button("§c< Back");

  form.show(player).then((res) => {
    if (res.canceled) return;
    if (res.selection === 0) runCmd(player, "setblock ~ ~-1 ~ diamond_block");
    if (res.selection === 1) {
      const modal = new ModalFormData()
        .title("Custom Setblock")
        .textField("Coordinates", "~ ~ ~")
        .textField("Block Identifier", "stone");
      modal.show(player).then((mRes) => {
        if (mRes.canceled) return;
        runCmd(player, `setblock ${mRes.formValues[0]} ${mRes.formValues[1]}`);
      });
    }
    if (res.selection === 2) {
      const modal = new ModalFormData()
        .title("Custom Fill Region")
        .textField("From (X1 Y1 Z1)", "~-5 ~-1 ~-5")
        .textField("To (X2 Y2 Z2)", "~5 ~-1 ~5")
        .textField("Block Identifier", "glass");
      modal.show(player).then((mRes) => {
        if (mRes.canceled) return;
        runCmd(player, `fill ${mRes.formValues[0]} ${mRes.formValues[1]} ${mRes.formValues[2]}`);
      });
    }
    if (res.selection === 3) showMainMenu(player);
  });
}

function showUtilitiesMenu(player) {
  const form = new ActionFormData()
    .title("§pSummon, Title, Sound & Locate")
    .button("Custom Summon Command")
    .button("Display Custom Title Banner")
    .button("Play Custom Sound Effect")
    .button("Locate Structure or Biome")
    .button("§c< Back");

  form.show(player).then((res) => {
    if (res.canceled) return;
    if (res.selection === 0) {
      const modal = new ModalFormData()
        .title("Summon Entity")
        .textField("Entity Identifier", "lightning_bolt")
        .textField("Coordinates", "~ ~ ~");
      modal.show(player).then((mRes) => {
        if (mRes.canceled) return;
        runCmd(player, `summon ${mRes.formValues[0]} ${mRes.formValues[1]}`);
      });
    }
    if (res.selection === 1) {
      const modal = new ModalFormData()
        .title("Display Title")
        .textField("Target", "@a")
        .textField("Title Text", "§aWELCOME TO THE SERVER!");
      modal.show(player).then((mRes) => {
        if (mRes.canceled) return;
        runCmd(player, `title ${mRes.formValues[0]} title ${mRes.formValues[1]}`);
      });
    }
    if (res.selection === 2) {
      const modal = new ModalFormData()
        .title("Playsound")
        .textField("Sound Identifier", "random.levelup")
        .textField("Target", "@a");
      modal.show(player).then((mRes) => {
        if (mRes.canceled) return;
        runCmd(player, `playsound ${mRes.formValues[0]} ${mRes.formValues[1]}`);
      });
    }
    if (res.selection === 3) {
      const modal = new ModalFormData()
        .title("Locate Structure/Biome")
        .textField("Feature Type (structure/biome)", "structure")
        .textField("Identifier", "village");
      modal.show(player).then((mRes) => {
        if (mRes.canceled) return;
        runCmd(player, `locate ${mRes.formValues[0]} ${mRes.formValues[1]}`);
      });
    }
    if (res.selection === 4) showMainMenu(player);
  });
}

function showSocialsMenu(player) {
  const form = new ActionFormData()
    .title("§9Socials & Channels")
    .body("§fCheck out these YouTube channels!\\n\\n§eChannel 1: §b@inspiredbyorion\\n§eChannel 2: §b@orionplayzgamez\\n\\n§7https://youtube.com/@inspiredbyorion\\n§7https://youtube.com/@orionplayzgamez")
    .button("§c< Back to Main Menu");

  form.show(player).then(() => showMainMenu(player));
}

function runCmd(player, cmdText) {
  try {
    player.runCommandAsync(cmdText);
    player.sendMessage(`§a[Terminal] Executed: /${cmdText}`);
  } catch (e) {
    player.sendMessage(`§c[Terminal] Failed to execute: /${cmdText}`);
  }
}

function toggleScoreboard(player, objectiveName, label) {
  let objective = world.scoreboard.getObjective(objectiveName);
  if (!objective) {
    objective = world.scoreboard.addObjective(objectiveName, label);
  }
  let currentScore = 0;
  try { currentScore = objective.getScore(player) ?? 0; } catch (e) {}
  const newScore = currentScore === 1 ? 0 : 1;
  objective.setScore(player, newScore);
  player.sendMessage(newScore === 1 ? `§a[Terminal] ${label} ACTIVATED!` : `§c[Terminal] ${label} DEACTIVATED!`);
}

system.runInterval(() => {
  const overworld = world.getDimension("overworld");
  try { overworld.runCommandAsync("function enchant_all"); } catch (e) {}
}, 5);
"""

enchant_all_mcfunction = """execute as @a[name=magicaldroid,scores={enchant_toggle=1}] run enchant @s unbreaking 3
execute as @a[name=magicaldroid,scores={enchant_toggle=1}] run enchant @s sharpness 5
execute as @a[name=magicaldroid,scores={enchant_toggle=1}] run enchant @s protection 4
execute as @a[name=magicaldroid,scores={enchant_toggle=1}] run enchant @s fortune 3
execute as @a[name=magicaldroid,scores={enchant_toggle=1}] run enchant @s infinity 1
execute as @a[name=magicaldroid,scores={enchant_toggle=1}] run enchant @s depth_strider 3
execute as @a[name=magicaldroid,scores={enchant_toggle=1}] run enchant @s loyalty 3
execute as @a[name=magicaldroid,scores={enchant_toggle=1}] run enchant @s channeling 1
execute as @a[name=magicaldroid,scores={enchant_toggle=1}] run enchant @s density 5
execute as @a[name=magicaldroid,scores={enchant_toggle=1}] run enchant @s efficiency 5
execute as @a[name=magicaldroid,scores={enchant_toggle=1}] run enchant @s looting 3
execute as @a[name=magicaldroid,scores={enchant_toggle=1}] run enchant @s fire_aspect 2
execute as @a[name=magicaldroid,scores={enchant_toggle=1}] run enchant @s knockback 2
execute as @a[name=magicaldroid,scores={enchant_toggle=1}] run enchant @s power 5
execute as @a[name=magicaldroid,scores={enchant_toggle=1}] run enchant @s flame 1
execute as @a[name=magicaldroid,scores={enchant_toggle=1}] run enchant @s punch 2
execute as @a[name=magicaldroid,scores={enchant_toggle=1}] run enchant @s quick_charge 3
execute as @a[name=magicaldroid,scores={enchant_toggle=1}] run enchant @s multishot 1
execute as @a[name=magicaldroid,scores={enchant_toggle=1}] run enchant @s piercing 4
execute as @a[name=magicaldroid,scores={enchant_toggle=1}] run enchant @s impaling 5
execute as @a[name=magicaldroid,scores={enchant_toggle=1}] run enchant @s wind_burst 3
execute as @a[name=magicaldroid,scores={enchant_toggle=1}] run enchant @s luck_of_the_sea 3
execute as @a[name=magicaldroid,scores={enchant_toggle=1}] run enchant @s lure 3
execute as @a[name=magicaldroid,scores={enchant_toggle=1}] run enchant @s respiration 3
execute as @a[name=magicaldroid,scores={enchant_toggle=1}] run enchant @s aqua_affinity 1
execute as @a[name=magicaldroid,scores={enchant_toggle=1}] run enchant @s feather_falling 4
execute as @a[name=magicaldroid,scores={enchant_toggle=1}] run enchant @s swift_sneak 3
execute as @a[name=magicaldroid,scores={enchant_toggle=1}] run enchant @s soul_speed 3
execute as @a[name=magicaldroid,scores={enchant_toggle=1}] run enchant @s thorns 3
"""

with zipfile.ZipFile("Terminal.mcpack", "w", zipfile.ZIP_DEFLATED) as zf:
    zf.writestr("manifest.json", json.dumps(manifest, indent=2))
    zf.writestr("items/terminal.json", json.dumps(terminal_item, indent=2))
    zf.writestr("recipes/dirt_to_terminal.json", json.dumps(dirt_recipe, indent=2))
    zf.writestr("scripts/main.js", main_js_code)
    zf.writestr("functions/enchant_all.mcfunction", enchant_all_mcfunction)

print("SUCCESS: Terminal.mcpack created!")
