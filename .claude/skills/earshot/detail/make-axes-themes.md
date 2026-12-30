# The eight axes and the themes

Detail for [docs/MAKE.md](../docs/MAKE.md#the-eight-axes) and [Themes](../docs/MAKE.md#themes). The full axes table, the full themes table with each preset's room, axis offsets and character, the theme-dict fields, and how keys, scales and voices are decided.

## The eight axes

Every design reads the same controls, so a word and a theme mean the same thing everywhere. Each axis runs from -1
to 1, with 0 = the sound as designed; a design reads only some of them, and the rest are reported as not used.

| axis | -1 .. +1 | what it does in the engines |
|---|---|---|
| `bright` | darker .. brighter | a harder mallet and more of the high modes; a higher filter cutoff or FM index; more top in noise; a tilt and the brighter members of a learned sound |
| `hard` | softer .. harder attack | mallet stiffness, attack time; a faster and louder onset layer; a learned sound's strikes |
| `ring` | shorter, drier .. longer ring | damping (struck: a quarter to four times the ring time); note lengths in a figure; tail length |
| `size` | smaller, lighter .. bigger, heavier | lower and longer, more low layer; a larger resonator or body; a learned thing 0.7-1.4 times as big |
| `space` | no room .. more room | the shared room's tail: -1 dry, +1 8 dB more and 1.6 times longer |
| `width` | narrower .. wider | stereo spread of the notes, the microphone pair, decorrelation |
| `energy` | gentler .. more intense | how hard it is played: level and timbre together; more events in a texture; the busier moments of a learned bed |
| `motion` | steadier .. more movement | the speed of a figure (0.7 to 1.4 times); LFOs, chorus and detune in a patch; the tempo of a music loop |

## Themes

A theme is what makes a set of sounds one product: one voice, one key, one room and offsets on the axes, applied to
every design that honours them (`earshot/sounds/theme.py`). Recorded sounds have no voice: a theme sets their room
and axes only.

| preset | voice | key | space | axes | says |
|---|---|---|---|---|---|
| `soft` | marimba (real) | C major | room | bright -0.2, hard -0.4 | a real marimba played softly: warm, rounded, mid-register: the default voice of the figures |
| `glass` | glockenspiel | D major | studio | bright +0.2, ring +0.1 | clear, bright, bell-like |
| `wood` | marimba (real) | G pentatonic | room | bright -0.1, ring -0.2 | a real marimba: warm, dry, organic |
| `felt` | felt_piano (a real upright piano) | F major | room | bright -0.3, hard -0.3 | an intimate soft piano |
| `tine` | kalimba | A pentatonic | room | ring -0.1 | plucked tines: friendly, playful |
| `metal` | vibraphone | E major | studio | ring +0.2 | smooth sustained metal bars |
| `electric` | electric_piano | Eb major | room | bright -0.1 | a mellow electric piano |
| `digital` | glass_pluck | B major | dry | bright +0.2, hard +0.2 | clean synthetic tones: precise, modern |
| `retro` | square_lead | C major | dry | hard +0.3 | chip-style: 8-bit games |

The fields of a theme dict (`{"base": "wood", "key": "D"}` changes a preset; a dict without `base` starts empty):

| field | meaning |
|---|---|
| `voice` | the instrument or patch that plays every figure ([Voices](../docs/MAKE.md#voices)) |
| `key`, `scale` | the key every tonal design is moved into (C, C#, Db ... B); the scale (major, minor, pentatonic, minor_pentatonic, lydian, dorian, whole_tone) |
| `space` | the room: dry, booth, room, studio, hall, plate, cathedral (`earshot/synth/space.py`) |
| `axes` | offsets added to every request's axes |
| `material` | the material of the theme's taps and clicks (recorded; the voice is what plays the figures) |
| `says` | a description, for people |

A minor scale (`minor`, `minor_pentatonic`) turns every figure's major thirds, sixths and sevenths into minor ones;
the other scales leave the figures' intervals as designed. The words of a request lay their key and scale over the
theme's, and a material or voice in the request wins over the theme's voice. A request for an interface or motion
job gets a figure only when its words ask for music (an instrument, a chime, a jingle, a melody, a motif) or for
chip sound, or a theme is named; otherwise it gets the normal sounds of the interface set or the film group. Without
a theme or a voice in the request, figures play the real marimba: a bell, a glockenspiel or a glass timbre only
when asked for (glass, glockenspiel and synthesised voices were judged poor by ear for interface sounds). An instrument
named in the request plays the figure: "a notification on a harp", "a success sound with pizzicato strings", "an
error sound on a soft piano" (`felt_piano`), or `--voice harp`. A few game figures keep the voice they were written
for (`coin/bright`: a glockenspiel).
