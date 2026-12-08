# Project Notes

## Milestone 1 — platform validation
Establish the AOD package format and resource structure accepted by MIUI 12.5.5 on the Redmi Note 10. Do not substitute an Android DreamService/screensaver for native MIUI AOD.

- Confirm supported Xiaomi AOD authoring format and package structure.
- Confirm whether a user-created AOD can be applied without root.
- Build and export a minimal test package before the full design.
- Record regional/account restrictions separately from device compatibility.

## Milestone 2 — exact reference recreation
Use [REFERENCE-RECREATION.md](REFERENCE-RECREATION.md) as the authoritative brief. The old gold layout is obsolete. Reconstruct the monochrome dial geometry and all static elements from the recovered screenshot.

## Milestone 3 — time and rotation
Use system time as the source of truth. The dial's angle is 6 degrees per elapsed minute, clockwise, and must be recomputed after wake/restart. The time/date text does not rotate.

Xiaomi's AOD-specific guidance specifies a one-minute time refresh and a two-minute position shift during idle, and says MAML cannot override those idle intervals. Generic MAML supports a `DateTime.Second` updater, but that does not guarantee second-by-second motion in idle AOD. The current expression includes seconds for preview/runtime contexts; physical idle behavior must be measured.

## Milestone 4 — device testing
On Redmi Note 10 / MIUI 12.5.5, verify package import, AOD activation, sleep/wake persistence, time formats, date, battery and charging state, burn-in mitigation, memory, and idle drain. Record results; do not claim compatibility before testing.

## Milestone 5 — optional theme expansion
Only after the AOD works reliably, consider matching lock-screen styling, icons, and wallpapers. Keep the landscape bedside layout separate and unapproved unless explicitly requested.
