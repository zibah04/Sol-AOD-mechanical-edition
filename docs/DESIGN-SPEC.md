# Mechanical Edition — visual specification

## Source of truth
The recovered reference screenshot supplied by the user is authoritative. This replaces the earlier champagne-gold exploration. Do not treat the old gold prototype as the approved design.

## Visual composition
- Canvas: portrait 1080 × 2400 logical design basis; verify scaling in Xiaomi's editor and on the Redmi Note 10.
- Background: pure black.
- Mechanical dial: large circular minute track on the left, deliberately cropped by the left display edge.
- Dial marks: thin, understated grey-white ticks; numbered minute intervals at five-minute increments.
- Main time: large white hour digits, positioned left of centre.
- Minute capsule: smaller white minute digits inside a thin white/grey rounded outline; no filled background.
- Date: compact uppercase date to the right of the time.
- Weekday: uppercase, letter-spaced, directly beneath the date.
- Battery: small unobtrusive battery glyph and percentage near the lower part of the display.

## Reference sample values
The uploaded image happens to show 01:05, 08 NOV 2024, FRIDAY, and 9%. These are visual examples only. All values must come from the device at runtime.

## Motion contract
- Only the mechanical dial rotates.
- Clockwise, one revolution per hour (6 degrees per minute).
- Digital hour/minute, date, weekday, and battery remain stationary.
- Rotation angle must be derived from current system time, not from a counter that loses state during sleep or process restart.
- Use minute-level interpolation/update as the baseline supported AOD behavior. The requested perfectly continuous second-by-second motion must not be assumed possible while the panel is in Xiaomi's low-power idle state.

## Fidelity constraints
Preserve the reference's layout, proportions, cropping, typography hierarchy, capsule outline, date alignment, weekday tracking, and battery placement. No gold accents, decorative gears, gradients, glow, extra icons, or unrequested animation.

## Current implementation caveat
The existing `aod/content/manifest.xml` is a gold-colored placeholder with a different layout and decorative circles. It is not an implementation of this specification and must be replaced, not incrementally polished.
