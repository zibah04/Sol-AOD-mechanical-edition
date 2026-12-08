# Sol — Mechanical Edition

A minimalist native Xiaomi Always-On Display recreation for the **Redmi Note 10 / MIUI 12.5.5**.

## Authoritative design

The recovered user reference image is the single visual source of truth. The current approved direction is:
- Pure-black AMOLED background.
- Oversized, partially cropped circular minute dial on the left.
- Fine, low-contrast grey-white tick marks and restrained numbered intervals.
- Large white digital hour at the centre-left.
- Smaller white minute value inside a thin rounded capsule.
- Compact date and weekday block to the right.
- Small battery indicator near the lower portion of the display.
- No gold, gears, gradients, glow, or additional decoration.

See [the reference recreation specification](docs/REFERENCE-RECREATION.md).

## Target device
- Redmi Note 10 (sunny), 1080 × 2400
- MIUI Global 12.5.5.0 (RKGMIXM), Android 11
- No root access intended

## Repository layout
- `aod/` — native Xiaomi MAML AOD source and metadata
- `assets/source/` — editable source artwork
- `assets/previews/` — reference and device previews
- `docs/` — design, compatibility, and publishing documentation
- `theme/` — full theme integration, only after the AOD works

## Status
The existing MAML is an early structural prototype, not a validated package. It previously described a different gold design and must be reconciled with the recovered monochrome reference before being treated as implementation. No compatibility or installability claim is made until Xiaomi-editor export and real-device tests pass.

## Development order
1. Reconstruct the reference geometry.
2. Implement the dial and its system-time-driven rotation.
3. Synchronise the stationary digital time, date, weekday, and battery.
4. Validate MAML/runtime behavior and the idle refresh limitations.
5. Export and test on the Redmi Note 10.
6. Optimise burn-in safety and battery consumption.
