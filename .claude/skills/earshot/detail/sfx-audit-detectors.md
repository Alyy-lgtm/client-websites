# Audit detectors — detail

## Warning codes

| code | what | from |
|---|---|---|
| clicks, edge | isolated discontinuities inside the sound; a first / last sample off zero | `polish.clicks` |
| clipping | flat tops at the peak, samples over full scale | `polish.clipping` |
| dc | an offset above −40 dB re peak | `polish.dc` |
| ring | a metallic comb in the tail (z > 15) | `polish.ring` |
| truncated | a tail cut while still decaying, above −45 dB; a note for the categories whose stop is the design (riser, pro_riser, pro_zip, glitch, pro_glitch, pro_impact) and for any sound that ends on its loudest moment | `polish.truncated` |
| silent | nothing to hear: a sample peak under −60 dBFS, or less than 5 ms within 40 dB of the peak (the shortest bank sound holds 9 ms): digital silence, or a take faded to nothing | `sfx.live_ms` |
| silence | digital silence inside the sound (a note for glitches) | `polish.silence` |
| tail | the tail rises again by more than 6 dB (a note: a roll, a second event, a double member) | `polish.tail` |
| rising_glide | a tonal sound whose pitch climbs more than 4 semitones over at least 50 ms: the rising "synth whip"; a note for the drip category when the climb is one a bubble makes (0.4) | `sfx.rising_glide`, `recipes/drip.allows` |
| stacked, pre_swell | for a hit (role hit / land): two separate attacks, or more than 100 ms of build before the hit | `sfx.layers` |
| pitch_off | a render with a pitch knob whose measured note is more than 50 cents off (bank renders and kit takes) | `knobs.pitch_warning` |

## Glide detector

Tracks the strongest partial in 21 ms frames every 5 ms where it holds at least half of the frame's 80 Hz–10 kHz energy within ±3 semitones (a tone, also a fast smeared sweep; a noise band does not), splits the track where it jumps more than 3 semitones, and reports the largest climb of its 5-frame median. On the 183 finals it flags pro_zip up / up_hi / arc (+20 to +64 semitones), the zip and sweep leads of logo_sting zip_ping and pro_logo_sting sweep_hit, and two bubble pops (pop/2, pro_pop/bloop: +6 semitones in 55–75 ms, a physical bubble); falling sweeps, bells and plucks read 0.

## Layer heuristic

Reads a 25 ms RMS envelope (peaks within 6 dB of the loudest, 10 dB of dip between them, in the first 0.5 s): two noise hits 60 or 120 ms apart read 2, a gated grain texture reads 1 (pro_impact short / air / swell: 1; deep: 2; rumble: 3); impact swell builds 220 ms before its hit.

## The drip allowance (0.4)

A water drop's bubble rises as the cavity closes, by design. For the drip category a climb of at most 14 st that starts within the first 60 ms and is done within 250 ms (`drip.allows`) is a note; any other rising tone, and any climb in another category, stays the rising-glide warning. drip/bloop (about 5 st over 0.1–0.15 s) is the member that needs it; the other drips rise inside the 50 ms window.

## Flagged bank sounds

The same 16 as in 0.3: the three rising zips, the two logo-sting leads, the two rising bubbles, typing_key light and laptop (comb ring), pro_hover_tick air and glass (clicks), hover_tick detent and pro_typing_key soft (truncated), glitch dropout and logo_sting reverse_bloom, pro_shimmer m3 (ring). The presets use none of them.

All 15 fitted sounds are clean at their own seed; on some new seeds the small bell and the lubed key show a comb ring in the tail, as their recordings do (the presets use neither).
