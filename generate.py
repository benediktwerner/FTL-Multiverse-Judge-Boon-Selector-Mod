#!/usr/bin/env python3

import glob
import re
from typing import TypedDict

import yaml


class BoonsConfig(TypedDict):
    vanilla: list[Boon]
    mods: dict[str, list[Boon]]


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

for boon in boons["vanilla"]:
    any_boon_list.append(f"<name>ACH {boon["achievement"]}</name>")
    random_boon_events.append(
        f"""<event name="{boon["event"]}" req="ACH {boon["achievement"]}"/>"""
    )
    boon_choices.append(f"""<choice hidden="true" req="ACH {boon["achievement"]}">""")
    boon_choices.append(f"""    <text>{boon["text"]}</text>""")
    boon_choices.append(f"""    <event load="{boon["event"]}"/>""")
    boon_choices.append(f"""</choice>""")

for name, mod_boons in boons["mods"].items():
    name = re.sub(r"\W+", "_", name).upper()
    for boon in mod_boons:
        if "achievements" in boon:
            ach_name = f"JUDGE_BOON_SELECTOR_ANY_ACH_{'_'.join(boon["achievements"])}"

            custom_reqs.append(f"""<req name="{ach_name}">""")
            for ach in boon["achievements"]:
                custom_reqs.append(f"    <name>ACH {ach}</name>")
            custom_reqs.append("</req>")
        else:
            ach_name = boon["achievement"]

        any_boon_list.append(f"<name>ACH {ach_name}</name>")

        random_boon_events.append(f"""<event req="ACH {ach_name}">""")
        random_boon_events.append(f"""    <loadEvent>{boon["event"]}</loadEvent>""")
        random_boon_events.append(f"""</event>""")

        boon_choices.append(f"""<choice hidden="true" req="ACH {ach_name}">""")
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
}

for template_file in glob.glob("templates/**/*.xml.append", recursive=True):
    with open(template_file) as f:
        content = f.read()

    for key, value in replacements.items():
        content = content.replace(key, value)

    output_file = template_file.replace("templates/", "", 1)
    with open(output_file, "w") as f:
        f.write(content)
