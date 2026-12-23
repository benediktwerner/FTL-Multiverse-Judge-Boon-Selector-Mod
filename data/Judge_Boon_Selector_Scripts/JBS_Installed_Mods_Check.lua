mods.Judge_Boon_Selector = {}

script.on_init(function()
    if mods.fr then
        Hyperspace.metaVariables.JBS_FORGOTTEN_RACES_INSTALLED = 1
    else
        Hyperspace.metaVariables.JBS_FORGOTTEN_RACES_INSTALLED = 0
    end
    if Hyperspace.Blueprints:GetWeaponBlueprint("FR_GOLDEN_BEAM_1").desc.cost > 0 then
        Hyperspace.metaVariables.JBS_FORGOTTEN_DIAMONDS_INSTALLED = 1
    else
        Hyperspace.metaVariables.JBS_FORGOTTEN_DIAMONDS_INSTALLED = 0
    end
    if Hyperspace.Blueprints:GetWeaponBlueprint("CLONE_CANNON_IPS_HOLO").desc.cost > 0 then
        Hyperspace.metaVariables.JBS_IPS_INSTALLED = 1
    else
        Hyperspace.metaVariables.JBS_IPS_INSTALLED = 0
    end
    if mods.Forgemaster then
        Hyperspace.metaVariables.JBS_FORGEMASTER_INSTALLED = 1
    else
        Hyperspace.metaVariables.JBS_FORGEMASTER_INSTALLED = 0
    end
    if CNC_WEAPONS_INFO then
        Hyperspace.metaVariables.JBS_C_C_WEAPONS_RENEGADE_COLLECTION_INSTALLED = 1
    else
        Hyperspace.metaVariables.JBS_C_C_WEAPONS_RENEGADE_COLLECTION_INSTALLED = 0
    end
    if mods.fishing then
        Hyperspace.metaVariables.JBS_FISHIER_THAN_LIGHT_INSTALLED = 1
    else
        Hyperspace.metaVariables.JBS_FISHIER_THAN_LIGHT_INSTALLED = 0
    end
    if Hyperspace.Blueprints:GetWeaponBlueprint("CLONE_CANNON_DEEPONE").desc.cost > 0 then
        Hyperspace.metaVariables.JBS_DARKEST_DESIRE_INSTALLED = 1
    else
        Hyperspace.metaVariables.JBS_DARKEST_DESIRE_INSTALLED = 0
    end
    if mods.aea then
        Hyperspace.metaVariables.JBS_OUTER_EXPANSION_INSTALLED = 1
    else
        Hyperspace.metaVariables.JBS_OUTER_EXPANSION_INSTALLED = 0
    end
    if mods.lilyinno then
        Hyperspace.metaVariables.JBS_LILY_S_INNOVATIONS_INSTALLED = 1
    else
        Hyperspace.metaVariables.JBS_LILY_S_INNOVATIONS_INSTALLED = 0
    end
    if mods.lilybeams then
        Hyperspace.metaVariables.JBS_LILY_S_BEAM_EMPORIUM_INSTALLED = 1
    else
        Hyperspace.metaVariables.JBS_LILY_S_BEAM_EMPORIUM_INSTALLED = 0
    end
    if mods.rk then
        Hyperspace.metaVariables.JBS_RADIKAL_SECTOR_INSTALLED = 1
    else
        Hyperspace.metaVariables.JBS_RADIKAL_SECTOR_INSTALLED = 0
    end
    if mods.alder then
        Hyperspace.metaVariables.JBS_ALDER_S_ADDITIONS_INSTALLED = 1
    else
        Hyperspace.metaVariables.JBS_ALDER_S_ADDITIONS_INSTALLED = 0
    end
end)
