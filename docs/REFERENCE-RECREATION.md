# Reference Recreation — implementation handover

## Reference asset
The user-provided recovered reference is the visual authority. It is a 691 × 1536 screenshot. It includes image-viewer/status/navigation chrome around the AOD artwork, so those phone UI controls are not part of the theme. Recreate only the black AOD composition.

## Read of the artwork
- The main clock composition is horizontally centred around the middle of the display height.
- The circular minute dial occupies the left side and is intentionally clipped by the display edge.
- Multiple concentric/radial tick tracks and five-minute labels create the mechanical scale. The marks are very low contrast.
- The digital time is a horizontal row: oversized hour, then a thin outlined pill containing the smaller minute value.
- Date and weekday form a separate right-aligned visual block to the right of the capsule.
- A tiny battery glyph and percentage sit well below the clock, close to the lower fifth of the active artwork.
- The artwork is monochrome: white primary text, muted grey mechanical marks and secondary text, black background.

## Clock semantics
The dial represents minute progression through an hour. It rotates clockwise by 6 degrees for every elapsed minute, making one full revolution per hour. The hour/minute readout remains upright and stationary. Date, weekday, and battery are independent stationary data.

Use an absolute angle derived from the current system time. Do not accumulate angle in a variable across frames: deriving it from system time makes wake/restart recovery deterministic. The natural angle is:
`rotation_degrees = (minute + second / 60) * 6`
This is the intended mathematical behavior. Whether second-level interpolation is visibly refreshed in low-power AOD must be tested; Xiaomi's AOD-specific idle policy specifies a one-minute time refresh and a two-minute position shift; MAML cannot override those idle intervals. Generic MAML supports `DateTime.Second`, but the AOD idle policy may still quantise actual updates. Do not force a continuous animation loop to bypass that policy.

## Implementation architecture
1. **Rotating artwork layer:** transparent dial-only artwork, centred on its own dial pivot, with rotation computed from system time. No digital text or date may be included in this rotating asset.
2. **Static layout layer:** hour digits, minute capsule, date, weekday.
3. **Dynamic data layer:** current system time/date and battery percentage/charging state. Keep data-bound text separate from the dial artwork.

## Work sequence
1. Replace the obsolete gold prototype geometry and palette.
2. Create a vector master for the tick tracks and labels, then rasterise to a compact transparent asset only if native MAML primitives cannot reproduce it cleanly.
3. Confirm the exact supported MAML rotation mechanism and whether a Group or Image pivot behaves correctly in the AOD editor/runtime.
4. Bind the dial angle to system time; test after screen sleep, wake, and AOD process restart.
5. Implement static text and battery.
6. Validate the exported package and install it on the Redmi Note 10.

## Non-negotiable acceptance checks
- Black background; no gold.
- Only the dial rotates.
- Digital time remains level and stationary.
- The dial advances clockwise and completes one turn per hour.
- No accumulated-state drift after sleep/restart.
- No false claim of second-smooth motion unless verified on the phone.
- No claim of MIUI compatibility until the package has been imported and exercised on the target device.


## First implementation pass (reference-recreation branch)

The first live MAML pass now contains:
- A separate `rotatingDial` group with two concentric mechanical tracks.
- 60 outer minute ticks and 30 secondary ticks, plus twelve five-minute labels.
- A dial pivot at (-82, 1200) on the 1080 × 2400 design canvas.
- Rotation expression `#minute*6+#second*0.1`, i.e. six degrees per minute with second interpolation whenever the runtime supplies second updates.
- Static hour/minute readouts and an unfilled outlined capsule outside the rotating group.
- Live uppercase date and weekday expressions, plus battery level display.

### Important validation boundary

Xiaomi's official AOD guidance says the idle AOD system refreshes time once per minute and shifts screen position once every two minutes, and that MAML cannot override those intervals. The source requests second-level updates so the expression can interpolate in a capable preview/runtime, but **continuous second-by-second rotation in actual idle AOD is not yet proven and must not be promised**. On the target phone, the expected minimum reliable behavior may be one discrete angle update per minute.

The group transform, exact font metrics, clipping, text baselines, and final layout still require parsing in Xiaomi's AOD Editor and visual inspection on the Redmi Note 10. Structural XML validation is not equivalent to Xiaomi runtime validation.


## Transform implementation correction

The dial container is implemented as a MAML `Layer`, not a plain `Group`, because the documented `Layer` supports pivot/rotation/scale translation updates. It uses `hardware="false"` to avoid an unnecessary off-screen hardware buffer for this simple vector dial. The Xiaomi editor must still confirm that the negative X pivot is handled as expected on the target runtime.
