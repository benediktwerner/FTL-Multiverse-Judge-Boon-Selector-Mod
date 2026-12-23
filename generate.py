#!/usr/bin/env python3

import glob
import re
from typing import TypedDict

import yaml


class BoonsConfig(TypedDict):
    vanilla: list[Boon]
    mods: dict[str, Mod]


class Mod(TypedDict):
    installed_check: InstalledCheck
    boons: list[Boon]


class InstalledCheck(TypedDict):
    lua: str
    blueprint: str


class Boon(TypedDict):
    achievement: str
    achievements: list[str]
    text: str
    event: str


with open("boons.yaml") as f:
    boons: BoonsConfig = yaml.safe_load(f)

any_boon_list = []
custom_reqs = []
random_boon_events = []
boon_choices = []
check_installed_mods = []

for boon in boons["vanilla"]:
    any_boon_list.append(f"<name>ACH {boon["achievement"]}</name>")
    random_boon_events.append(f"""<event name="{boon["event"]}" req="ACH {boon["achievement"]}"/>""")
    boon_choices.append(f"""<choice hidden="true" req="ACH {boon["achievement"]}">""")
    boon_choices.append(f"""    <text>{boon["text"]}</text>""")
    boon_choices.append(f"""    <event load="{boon["event"]}"/>""")
    boon_choices.append(f"""</choice>""")

for name, mod in boons["mods"].items():
    name = re.sub(r"\W+", "_", name).upper()
    req_mod_installed = f"JBS_{name}_INSTALLED"

    installed_check = mod["installed_check"]
    if lua := installed_check.get("lua"):
        check_installed_mods.append(f"if {lua} then")
    elif blueprint := installed_check.get("blueprint"):
        check_installed_mods.append(f'if Hyperspace.Blueprints:GetWeaponBlueprint("{blueprint}").desc.cost > 0 then')
    else:
        assert False, f"Mod {name} has no installed check configured"
    check_installed_mods.append(f"    Hyperspace.metaVariables.{req_mod_installed} = 1")
    check_installed_mods.append("else")
    check_installed_mods.append(f"    Hyperspace.metaVariables.{req_mod_installed} = 0")
    check_installed_mods.append("end")

    for boon in mod["boons"]:
        if "achievements" in boon:
            req = f"JBS_ANY_ACH_{'_'.join(boon["achievements"])}"
            req_installed = f"JBS_ANY_{"_".join(boon["achievements"])}_INSTALLED"

            custom_reqs.append(f"""<req name="{req}">""")
            for ach in boon["achievements"]:
                custom_reqs.append(f"    <name>ACH {ach}</name>")
            custom_reqs.append("</req>")
        else:
            req = "ACH " + boon["achievement"]
            req_installed = f"JBS_{boon["achievement"]}_INSTALLED"

        custom_reqs.append(f"""<req name="{req_installed}" type="all">""")
        if req.startswith("ACH "):
            custom_reqs.append(f"""    <req lvl="1">""")
            custom_reqs.append(f"""        <name>{req}</name>""")
            custom_reqs.append(f"""    </req>""")
        else:
            custom_reqs.append(f"""    <req type="any" load="{req}">""")
        custom_reqs.append(f"""    <req lvl="1">""")
        custom_reqs.append(f"""        <name>{req_mod_installed}</name>""")
        custom_reqs.append(f"""    </req>""")
        custom_reqs.append(f"""</req>""")

        any_boon_list.append(f"<name>{req_installed}</name>")

        random_boon_events.append(f"""<event req="{req_installed}">""")
        random_boon_events.append(f"""    <loadEvent>{boon["event"]}</loadEvent>""")
        random_boon_events.append(f"""</event>""")

        boon_choices.append(f"""<choice hidden="true" req="{req_installed}">""")
        boon_choices.append(f"""    <text>{boon["text"]}</text>""")
        boon_choices.append(f"""    <event>""")
        boon_choices.append(f"""        <loadEvent>{boon["event"]}</loadEvent>""")
        boon_choices.append(f"""    </event>""")
        boon_choices.append(f"""</choice>""")

replacements = {
    "%ANY_BOON_LIST%": "\n        ".join(any_boon_list),
    "%CUSTOM_REQS%": "\n    ".join(custom_reqs),
    "%RANDOM_BOON_EVENTS%": "\n        ".join(random_boon_events),
    "%BOON_CHOICES%": "\n    ".join(boon_choices),
    "%CHECK_INSTALLED_MODS%": "\n    ".join(check_installed_mods),
}

for template_file in glob.glob("templates/**/*.*", recursive=True):
    with open(template_file) as f:
        content = f.read()

    for key, value in replacements.items():
        content = content.replace(key, value)

    output_file = template_file.replace("templates/", "", 1)
    with open(output_file, "w") as f:
        f.write(content)
