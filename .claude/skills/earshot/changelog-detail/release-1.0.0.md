# Release 1.0.0 — 2026-11-20

The 1.0.0 change record: what changed, what was removed and what was
fixed in this release, with issue numbers and contributors. The behaviour
added in 1.0.0 — asking for a sound, building what the catalogue lacks,
recipes, the catalogue, sets, listening — is described in full in the main
`CHANGELOG.md` and is not repeated here.

Community fixes in this release: thanks to @Bortlesboat, @anascherif and
@liugedragon.

## Changed in 1.0.0

- A lighter install: the base install is numpy, scipy, soundfile, soxr and
  numba (new: it compiles the synthesis loops), which is all that making
  sounds needs. torch, transformers and librosa moved to the `listen` extra,
  librosa also to `measure`, matplotlib and pillow to `images`, and `all`
  brings every extra.
- A command, MCP tool or Python function that needs a missing extra stops
  with one sentence that names the package and the `pip install` command
  (`earshot.extras`, also from `earshot.api`); importing earshot and making
  sounds never load torch or librosa. `earshot doctor` reports which extras
  are installed and does not count a missing extra as a problem.
- The README puts making first and listening second; the notes of 0.4 and
  earlier moved to a short history.
- Package metadata: version 1.0.0, development status Beta, a description
  and keywords for both halves; the learned models, textures, drum strokes,
  instrument notes, recipes and their credits ship as package data, and the
  source archive carries the changelog, the docs, the plugin's files and the
  tests' own files.
- Picture-only timelines and frame differences use far less memory (#31;
  thanks, @liugedragon).
- Eighteen learned things got better recordings (close, mostly lossless, the
  whole small action instead of a bare strike): a wall switch, a book shut
  and opened, a glass and a plate breaking, a bite, a punch, a camera
  shutter, steps on tile, concrete and snow, two glasses clinking, a knife
  swish, a golf swing, a pen cap, fingertips on a table, a spoon on a plate
  and a whip.
- Learned sounds are cleaner before their strike: what the rebuild smeared
  into the few milliseconds before a hit is held as low as the recording has
  it there (110 recordings, knocks, switches, keys, doors, a cork among
  them). Each was measured closer to its recording with its loudness, length
  and audit unchanged; `learned.LEAD` turns it off. The same repair for the
  faint hiss after a sound (`learned.TAIL`) is built and off: it did not hold
  on every take.
- The licence of rendered audio is stated (answers #21): everything earshot
  renders (`make`, `sfx`, `kit`, `forge`) belongs to whoever rendered it,
  free for any use, commercial too, without credit. The code stays MIT.

## Removed in 1.0.0

- pyloudnorm and scikit-learn are no longer dependencies: nothing in
  earshot imports them.

## Fixed in 1.0.0

- **`sheet` names the PNG by its real path** (#22; thanks, @Bortlesboat):
  the summary printed it ASCII-escaped.
- **Cue, kit and params JSON files with a byte order mark or in UTF-16
  load** (#24, closes #23; thanks, @anascherif). Windows PowerShell 5.1
  writes UTF-8 with a byte order mark (`Out-File -Encoding utf8`) and
  UTF-16 (`>`); `timeline --cues`, `kit render / check` and
  `forge --render --params` failed on such files.
- **A damaged scene-cut cache is scanned again** and written atomically
  (#26; thanks, @liugedragon).
- **`timeline --fresh` bypasses the decode and frame caches** too: it
  decodes the audio and scans the picture again (#27; thanks,
  @liugedragon).
- **Digital silence is counted across all channels** (#29; thanks,
  @liugedragon): `digital_silence_frac` is the share of frames where every
  channel is under 1e-6; one silent channel or phase cancellation no longer
  counts.
- **An empty picture-only range is an error** (#30; thanks, @liugedragon),
  not an empty timeline.
- **Fewer false guesses**: "toggle dark mode", "the front door", "a kitchen
  timer ringing" and "a riser" are no longer called guesses, and a number
  word read as the count is no longer "not understood"; the credits of the
  ambience textures name the seconds of the published recording.
