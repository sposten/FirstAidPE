# FirstAidPE — The "Pro Enough" Guide to First Aid

A friendly, practical, zero-gatekeeping first aid guide for students, young adults and families: what to do first, the few skills that save lives, and how to keep someone safe when help is hours away. It follows the 2024 AHA/American Red Cross first aid guidelines, the 2025 AHA CPR guidelines, Stop the Bleed and Wilderness Medical Society guidance, and it insists on one thing up front: take a hands-on class.

## Files in This Repository

- **[`pro-enough-first-aid-guide.md`](pro-enough-first-aid-guide.md)** — Full Markdown source (with Mermaid diagrams, tables, and exercises).
- **[`pro-enough-first-aid-guide.html`](pro-enough-first-aid-guide.html)** — Standalone, offline, print-ready HTML handout.
- **[`pro-enough-first-aid-guide.pdf`](pro-enough-first-aid-guide.pdf)** — Ready-to-share PDF version.
- **[`figures/`](figures/)** — SVG figures and `make_figures.py`, the script that generates them.

## What's Inside

1. **Part 1: The Bystander's Job** — Why first aid is learnable (and a 90-second history), why people freeze and how to unfreeze, scene safety and gloves, calling 911 well, consent and Good Samaritan laws.
2. **Part 2: Assessment and the Life-Savers** — Primary survey, head-to-toe and SAMPLE, CPR for adults, children and infants (2025 changes), AEDs, choking (back blows plus thrusts), severe bleeding (pressure, packing, tourniquets), shock and the recovery position.
3. **Part 3: Injuries** — Wounds and infection, burns, head/neck/spine (current spinal motion restriction guidance), fractures and improvised splints, chest and abdominal injuries, eye, nose and dental injuries.
4. **Part 4: Medical and Environmental Emergencies** — Heart attack and stroke (F.A.S.T.), seizures, fainting and diabetic emergencies, asthma and anaphylaxis, opioid overdose and naloxone, poisoning, heat illness, hypothermia and frostbite, drowning and lightning, bites and stings, mental health first aid and 988.
5. **Part 5: When Help Is Hours Away** — What changes in the backcountry, vital signs over time, SOAP notes and handoffs, evacuate-or-not decisions and satellite SOS, building kits for home, car and pack.
6. **Part 6: A Weekend at Hollow Pine Lake** — A running scenario: six friends, a sliced thumb, a rolled ankle, heat and a bee sting, then a serious fall with a tourniquet, a satellite 911 call and an hour of care until EMS takes over. Ends with "When You're Not Sure What's Wrong."
7. **Appendix A:** The "Pro Enough" First Aid Cheat Sheet (numbers, first moves, CPR table, bleeding, environmental numbers, myths).
8. **Appendix B:** A–Z Glossary.
9. **Appendix C:** Where to Learn More (hands-on courses, books, official guidelines, apps, sibling guides).

> **Not a substitute for training or medical care.** Take a hands-on CPR/AED, first aid and Stop the Bleed class, and a Wilderness First Aid course if you spend time outdoors. In an emergency, call 911 (or your local number).

## Build

```bash
~/Claude/pe-guides-kit/.venv/bin/python ~/Claude/pe-guides-kit/build_guide.py ~/Claude/FirstAidPE/pro-enough-first-aid-guide.md
```

Regenerate the figures with:

```bash
uv run --no-project --with numpy --with matplotlib python figures/make_figures.py
```

## Read It Online

The latest edition of this guide, and the rest of the series, is free at **[proenough.com/guides](https://proenough.com/guides/)**.

## Suggest a Change

Corrections and improvements are welcome. [Open an issue](../../issues/new/choose) to flag a mistake, or send a pull request that edits `pro-enough-first-aid-guide.md` (the HTML and PDF are rebuilt after merging). See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the details.

## License

© 2026 Sam Posten, ProEnough LLC. Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (see [`LICENSE`](LICENSE)). You're free to read, print, share, and adapt it, including for classes and workshops, as long as you credit "Sam Posten, ProEnough LLC (proenough.com)" and share adapted versions under the same license.
