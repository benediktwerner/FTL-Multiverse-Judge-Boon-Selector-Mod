# FTL Multiverse Judge Boon Selector Mod

[Download for Multiverse 5.4+](https://github.com/benediktwerner/FTL-Multiverse-Judge-Boon-Selector-Mod/releases/download/v1.12.0/Multiverse.Judge.Boon.Selector.ftl)

[Multiverse Forum Thread](https://ftlmultiverse.boards.net/thread/45/judge-boon-selector-mod)

Allows selecting the boon you receive from the Judges at the start of a run instead of it being based on the previous run. You can only select boons that you have already unlocked by presenting the corresponding crew/system/weapon to the Judges.

This obviously can screw with the balance a bit since some boons are rather OP but I don't really find the current system very satisfying since many of the boons only make sense if you play a rather similar ship/setup to what you just played (e.g. presenting crew generally improves playing the same race again or presenting a max Drone Control improves playing with Drones again).

![](screenshot.jpeg)

## Compatibility with other Multiverse addons

Currently, boons from Forgotten Races, Forgotten Diamonds, Insurrection+ Selection (IPS), Forgemaster, C&C Weapons: Renegade Collection, Fishier Than Light, Darkest Desire, Outer Expansion, Lily's Innovations, Lily's Beam Emporium, Alder's Additions, and RadiKal Sector are supported.

For this to work properly, make sure Judge Boon Selector is patched after them i.e. is lower in the patch order in Slipstream.

## Contributing

To add support for more boons, modify [boons.yaml](./boons.yaml), adding:

- The achievement unlocking the boon
- The description of the boon (displayed when the selection is offered)
- The event which grants the boon's benefits

When adding new mods, add an `install_check` to determine whether the mod is installed. This can be:
- A `lua` condition to evalue (typically `mods.theModName` if the mod sets a corresponding variable on the `mods` object)
- A weapon `blueprint` name added by the mod

If you're not sure or a mod can't be detected by either of those, just ask in an issue or PR or on Discord (@1vader).

Then run the `generate.py` Python script to re-generate the XML and Lua files. This requires Python and the `pyyaml` library which can be installed using `pip3 install pyyaml`.

### Changelog

- v1.12
  - Don't show boons from add-ons that aren't installed anymore (thanks to @Duodecimus and @Arc for helping with this!)
  - Added support for Lily's Beam Emporium boons (thanks to @Duodecimus)
- v1.11 Add support for RadiKal boons and new Lily's Innovations boons (thanks to @Icewav3)
- v1.10 Add support for Alder's Additions boons (thanks to @Duodecimus)
- v1.9 Add support for Lily's Innovations and new Darkest Desire boons
- v1.8 Add support for Outer Expansion boons
- v1.7.1 Fix compatibility with the latest Forgotten Races version (Haunted got renamed to Revenant)
- v1.7 (thanks to @neopryne)
  - Add support for Darkest Desire
  - Add support for Annelids boon from IPS
- v1.6
  - Add support for the new "Boon of The Precursors" (for Spherax) from Forgotten Races (thanks to @BBHood217)
  - Add support for the new "Boon of Virtuality" from IPS (thanks to @BBHood217)
  - Fix some typos (thanks to @BBHood217)
- v1.5 Add support for Fishier Than Light boons (thanks to @arcburnergit)
- v1.4 Add support for Forgemaster (thanks to @SansCipher) and C&C Weapons: Renegade Collection boons
- v1.3 Add support for Forgotten Diamonds boons
- v1.2 Add support for Forgotten Races and Insurrection+ Selection (IPS) boons
- v1.1 Update to Multiverse 5.4
- v1.0.1 Fix Blessing of Merchants name
- v1.0 First release (for Multiverse 5.3)
