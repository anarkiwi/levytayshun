# Layering

| Layer | Package | Role |
| --- | --- | --- |
| 4 | levytayshun | the C64 host of the lifter: devices, machine description, oracle, checks, SMC scenarios, C64 6502 → C |
| 3 | [deity-informant](https://github.com/anarkiwi/deity-informant) | the generic 6502/6510 lifter and 6502 → C translator |
| 2 | [awhbitahl](https://github.com/anarkiwi/awhbitahl), [dejennings](https://github.com/anarkiwi/dejennings) | observed and certified run facts, 6502 coverage; instruction text |
| 1 | [vagrant-moses](https://github.com/anarkiwi/vagrant-moses) | the C64 machine model: memory map, bus, ROMs, chips, cycle-exact 6510, native SMC recorder |

Each layer imports only layers below it. vagrant-moses imports nothing of levytayshun.
deity-informant is pinned exactly in the `dev` extra: its releases change the trap
tests' expectations, so each bump is its own reviewed change.
