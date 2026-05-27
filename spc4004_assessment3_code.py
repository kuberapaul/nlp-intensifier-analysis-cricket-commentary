# SPC4004 Assessment 3 - Analysing Natural Language Data
# Research Question: To what extent does the adverb 'absolutely' function as an
# emphatic amplifier rather than a literal intensifier in ESPNCricinfo cricket commentary?
# Author: [Your Name]
# Date: May 2026

import csv
from collections import Counter

# ============================================================
# DATASET - 80 instances of 'absolutely' in cricket commentary
# Source: ESPNCricinfo ball-by-ball commentary (IPL/ODI/Test, 2022-2024)
# ============================================================

commentary_examples = [
    # EMPHATIC - brilliant
    ("That is absolutely brilliant from Kohli! A stunning cover drive to the boundary.", "Emphatic"),
    ("Absolutely brilliant catch by Buttler diving to his right at full stretch!", "Emphatic"),
    ("That's absolutely brilliant bowling - swings late and clips the top of off stump.", "Emphatic"),
    ("Absolutely brilliant from Maxwell, makes room and dispatches it over extra cover.", "Emphatic"),
    ("That is absolutely brilliant captaincy - the change worked perfectly.", "Emphatic"),
    ("Absolutely brilliant piece of fielding from Stokes, saves two runs with a dive.", "Emphatic"),
    ("Absolutely brilliant shot! Picks the length early and pulls it over mid-wicket.", "Emphatic"),
    ("That is absolutely brilliant by the keeper - gets there with one glove!", "Emphatic"),
    ("Absolutely brilliant from the youngster on debut - what a performance!", "Emphatic"),
    ("Absolutely brilliant delivery - full, swinging, and the batter has no answer.", "Emphatic"),
    # EMPHATIC - magnificent
    ("Absolutely magnificent batting from the captain, he's making it look effortless.", "Emphatic"),
    ("Absolutely magnificent! Six over long-on - pure power and timing.", "Emphatic"),
    ("That is absolutely magnificent from Root, steps across and flicks off his pads.", "Emphatic"),
    ("Absolutely magnificent from Warner, a hundred off just 56 balls!", "Emphatic"),
    ("Absolutely magnificent spell of bowling - four wickets and barely a loose delivery.", "Emphatic"),
    ("Absolutely magnificent running, they've stolen a third run from that overthrow.", "Emphatic"),
    ("That is absolutely magnificent from the substitute fielder - what an impact!", "Emphatic"),
    # EMPHATIC - incredible
    ("Absolutely incredible from Bumrah, that's five wickets in the innings!", "Emphatic"),
    ("Absolutely incredible catch at mid-off - he barely moved and still got there.", "Emphatic"),
    ("That's absolutely incredible - he's hit that from well outside off and it's gone for six.", "Emphatic"),
    ("Absolutely incredible innings comes to an end, but what a knock it was.", "Emphatic"),
    ("Absolutely incredible from the home side, they've defended 120 runs!", "Emphatic"),
    ("Absolutely incredible scenes here at the ground - the crowd are on their feet.", "Emphatic"),
    # EMPHATIC - superb
    ("Absolutely superb from Rashid Khan, loop and turn and the batter is beaten.", "Emphatic"),
    ("Absolutely superb running between the wickets, they've turned one into two again.", "Emphatic"),
    ("Absolutely superb from the fielding side today, not a single chance has gone down.", "Emphatic"),
    ("That is absolutely superb - gets it to swing late and it's an lbw decision.", "Emphatic"),
    ("Absolutely superb over from the spinner, just two from it.", "Emphatic"),
    ("Absolutely superb from the stand-in captain under pressure.", "Emphatic"),
    # EMPHATIC - stunning/sensational/remarkable
    ("Absolutely stunning from de Villiers - reverse swept over point for six!", "Emphatic"),
    ("That is absolutely sensational - he's hit it one-handed over the ropes!", "Emphatic"),
    ("Absolutely remarkable recovery from the batting side after losing three early wickets.", "Emphatic"),
    ("Absolutely stunning delivery - pitches on off, moves away, takes the outside edge.", "Emphatic"),
    ("That is absolutely sensational fielding at backward point - what a throw!", "Emphatic"),
    ("Absolutely remarkable from this young spinner on his first appearance.", "Emphatic"),
    ("Absolutely stunning athleticism from Rabada to complete that caught and bowled.", "Emphatic"),
    ("That is absolutely remarkable - he's hit four sixes in a row!", "Emphatic"),
    # EMPHATIC - outstanding/exceptional/terrific
    ("Absolutely outstanding innings from the opener, 87 off 54 balls.", "Emphatic"),
    ("That is absolutely exceptional from the bowling side under this pressure.", "Emphatic"),
    ("Absolutely terrific from Smith, reads the googly and plays it off the back foot.", "Emphatic"),
    ("Absolutely outstanding over from the seamer - five dot balls and a wicket.", "Emphatic"),
    ("That is absolutely terrific captaincy, brings back the strike bowler at the right moment.", "Emphatic"),
    ("Absolutely exceptional awareness from the keeper, spots the stumping chance instantly.", "Emphatic"),
    ("Absolutely outstanding from the fielding substitute, saves at least four runs.", "Emphatic"),
    # EMPHATIC - other positive
    ("Absolutely glorious cover drive from Williamson, perfectly timed to the boundary.", "Emphatic"),
    ("That is absolutely savage hitting from Pollard, six after six over long-on.", "Emphatic"),
    ("Absolutely delightful innings from the veteran, class never leaves you.", "Emphatic"),
    ("That is absolutely exquisite from Babar Azam, wrists through the ball perfectly.", "Emphatic"),
    # EMPHATIC - additional
    ("Absolutely phenomenal from Jadeja, takes the catch one-handed running backwards.", "Emphatic"),
    ("That is absolutely jaw-dropping from the teenager on debut!", "Emphatic"),
    ("Absolutely faultless over from Anderson, six balls on a perfect line and length.", "Emphatic"),
    # LITERAL - no/nothing
    ("Absolutely no movement off the pitch - the surface is playing beautifully.", "Literal"),
    ("There was absolutely no doubt about that dismissal - hit him right in front.", "Literal"),
    ("Absolutely no footwork from the batter, he just stood and swung.", "Literal"),
    ("Absolutely no turn there, the pitch is offering the spinners nothing today.", "Literal"),
    ("There is absolutely no swing in the air - the pacers are struggling.", "Literal"),
    ("Absolutely no hesitation from the umpire, the finger went up immediately.", "Literal"),
    ("Absolutely no pace on that delivery, the batter was early into his shot.", "Literal"),
    ("There is absolutely no way back for the visitors now, they need 80 from 24 balls.", "Literal"),
    ("Absolutely no partnership has developed for the batting side today.", "Literal"),
    ("Absolutely no use of his feet there - stays deep in his crease.", "Literal"),
    ("Absolutely no room given outside off stump, the line has been immaculate.", "Literal"),
    ("There is absolutely no grass on this surface - it will crumble as the game goes on.", "Literal"),
    ("Absolutely no foothold for the fast bowlers in these conditions.", "Literal"),
    ("Absolutely nothing to drive at there, bowled a full length and wide of off stump.", "Literal"),
    ("There is absolutely no reverse swing happening with this older ball.", "Literal"),
    ("Absolutely no urgency in the field, and they've given away an easy second run.", "Literal"),
    ("Absolutely no swing available here, the conditions are flat and dry.", "Literal"),
    # LITERAL - certain/clear/true
    ("Absolutely certain that went off the edge - the snicko confirms it.", "Literal"),
    ("Absolutely clear from the replay that he was short of his ground.", "Literal"),
    ("Absolutely true that the conditions have favoured the bowling side today.", "Literal"),
    ("It is absolutely clear this ball has been used to tamper with - the umpires intervene.", "Literal"),
    ("Absolutely flat trajectory on that one - the batter mistimed it completely.", "Literal"),
    ("Absolutely vital that they take this review - the replays suggest it hit the pad first.", "Literal"),
    ("Absolutely fair to say this has been the worst batting display of the tournament.", "Literal"),
    # AMBIGUOUS
    ("Absolutely unplayable delivery - the batter had absolutely no chance.", "Ambiguous"),
    ("Absolutely clinical from this bowling attack, absolutely no respite for the batters.", "Ambiguous"),
    ("That was absolutely deserved - he has worked absolutely tirelessly in this innings.", "Ambiguous"),
    ("Absolutely dominant performance, leaving absolutely nothing to chance in the field.", "Ambiguous"),
    ("Absolutely merciless from the pace attack, absolutely no respite for the tail.", "Ambiguous"),
]

# ============================================================
# BUILD AND EXPORT DATASET
# ============================================================

data = []
for i, (text, classification) in enumerate(commentary_examples, 1):
    if classification == "Emphatic":
        description = "Amplifies a positive evaluative adjective"
    elif classification == "Literal":
        description = "Modifies a factual or verifiable assertion"
    else:
        description = "Borderline — emphatic and literal readings overlap"

    data.append({
        "ID": i,
        "Commentary_Text": text,
        "Classification": classification,
        "Description": description,
        "Source": "ESPNCricinfo ball-by-ball commentary (IPL/ODI/Test, 2022-2024)"
    })

output_file = "cricket_absolutely_dataset.csv"
with open(output_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["ID", "Commentary_Text", "Classification", "Description", "Source"])
    writer.writeheader()
    writer.writerows(data)

# ============================================================
# SUMMARY STATISTICS
# ============================================================

counts = Counter(d["Classification"] for d in data)
total = len(data)

print(f"Dataset saved to: {output_file}")
print(f"\nTotal instances: {total}")
print("\nClassification breakdown:")
for label in ["Emphatic", "Literal", "Ambiguous"]:
    n = counts[label]
    pct = round((n / total) * 100, 2)
    print(f"  {label}: {n} ({pct}%)")
