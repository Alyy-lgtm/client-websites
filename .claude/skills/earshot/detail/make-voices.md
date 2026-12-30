# Voices

Detail for [docs/MAKE.md](../docs/MAKE.md#voices). Every voice a figure or a note can be played by, with engine, material, range, default and what it sounds like.

`earshot.synth.voices.table()`: every voice a figure or a note can be played by — about 64 of them. Ranges are the playable notes; a
pitch outside is moved by octaves.

| voice | engine | material | range | default | sounds like |
|---|---|---|---|---|---|
| glockenspiel | struck | metal | C5-C8 | C6 | a glockenspiel note |
| celesta | struck | metal | C4-C8 | C5 | a celesta note |
| vibraphone | struck | metal | F3-F6 | F4 | a vibraphone note |
| marimba | played (real recordings) | wood | A2-D6 | C5 | a marimba note: a rosewood marimba struck with yarn mallets |
| xylophone | struck | wood | F4-C8 | C6 | a xylophone note |
| crotales | struck | metal | C6-C8 | C7 | a crotale note |
| kalimba | struck | tine | G3-E6 | C5 | a kalimba note |
| music_box | struck | tine | C4-C8 | C6 | a music box note |
| tubular_bell | struck | metal | C4-G5 | C5 | a tubular bell |
| wind_chime | struck | metal | C5-C8 | E6 | a wind chime |
| triangle | struck | metal | D3-D5 | A3 | a triangle |
| hand_bell | struck | metal | C3-C8 | C5 | a handbell |
| church_bell | struck | metal | G2-C6 | G4 | a church bell |
| singing_bowl | struck | metal | C3-C6 | A3 | a singing bowl |
| wine_glass | struck | glass | C5-C7 | G5 | a wine glass ringing |
| handpan | struck | metal | C3-C5 | A3 | a handpan note |
| steel_drum | struck | metal | C4-E6 | C5 | a steel drum note |
| wood_block | struck | wood | C5-C7 | C6 | a wood block |
| cowbell | struck | metal | C4-C6 | C#5 | a cowbell |
| coin | struck | metal | C8-C10 | E9 | a coin ringing |
| glass_clink | struck | glass | C5-C7 | D6 | two glasses clinking |
| metal_ping | struck | metal | C5-C8 | C7 | a metal ping |
| felt_piano | played (real recordings) | felt | A2-D#6 | C5 | a soft felt piano note: an upright piano played softly |
| grand_piano | strings | piano | A0-C8 | C4 | a grand piano note |
| electric_piano | strings | electric | E1-E7 | C4 | an electric piano note |
| reed_piano | strings | electric | A1-C7 | C4 | a reed electric piano note |
| harp | played (real recordings) | string | A2-F6 | C5 | a harp note |
| nylon_guitar | strings | string | E2-B5 | A3 | a classical guitar note |
| steel_guitar | strings | string | E2-E6 | A3 | an acoustic guitar note |
| muted_guitar | strings | string | E2-E5 | E3 | a palm-muted guitar note |
| pizzicato | played (real recordings) | string | G#2-C6 | C5 | a pizzicato string note: a cello section, a solo violin above B4 |
| koto | strings | string | C3-C6 | D4 | a koto note |
| upright_bass | strings | string | E1-G4 | D2 | an upright bass note |
| harpsichord | strings | string | F1-F6 | C4 | a harpsichord note |
| dulcimer | strings | string | D3-D6 | A4 | a hammered dulcimer note |
| banjo | strings | - | C3-D6 | D4 | a banjo note |
| soft_pluck | patches (pluck) | synth | C3-C7 | C5 | a soft rounded synthesizer pluck |
| glass_pluck | patches (pluck) | synth | C4-C7 | E5 | a bright glassy FM synthesizer pluck |
| muted_pluck | patches (pluck) | synth | E2-E5 | A3 | a muted synthesizer pluck |
| bubble | patches (pluck) | synth | C4-C7 | G5 | a soft bubble pop |
| warm_keys | patches (key) | synth | C2-C6 | C4 | warm analog synthesizer keys |
| fm_keys | patches (key) | synth | C2-C7 | C4 | a glassy FM electric piano note |
| fm_bell | patches (bell) | synth | C4-C7 | A5 | an FM synthesizer bell |
| mallet_synth | patches (key) | synth | C3-C7 | G4 | a synthesizer mallet note |
| square_lead | patches (lead) | synth | C3-C6 | A4 | a soft square wave synthesizer lead with vibrato |
| saw_lead | patches (lead) | synth | C3-C6 | A4 | a sawtooth synthesizer lead |
| warm_pad | patches (pad) | synth | C2-C6 | C4 | a warm analog synthesizer pad |
| air_pad | patches (pad) | synth | C3-C6 | C5 | a breathy airy synthesizer pad |
| glass_pad | patches (pad) | synth | C3-C6 | C5 | a glassy shimmering FM synthesizer pad |
| string_pad | patches (pad) | synth | C2-C6 | C4 | a string ensemble synthesizer pad |
| drone | patches (pad) | synth | A0-D3 | D2 | a dark low synthesizer drone |
| sub_swell | patches (pad) | synth | E1-E2 | A1 | a low sub bass swell |
| sub_bass | patches (bass) | synth | C1-C3 | G1 | a deep clean sub bass note |
| round_bass | patches (bass) | synth | C1-C4 | E2 | a round warm synthesizer bass note |
| reese_bass | patches (bass) | synth | C1-C3 | G1 | a reese bass |
| pluck_bass | patches (bass) | synth | C1-C4 | E2 | a plucked synthesizer bass note |
| kick_808 | patches (bass) | synth | C1-C3 | G1 | an 808 kick drum |
| braam | patches (hit) | synth | A0-A2 | D2 | a cinematic braam |
| stab | patches (hit) | synth | C3-C5 | C4 | a synthesizer chord stab |
| zap | patches (fx) | synth | A3-A5 | A4 | a laser zap |
| power_up | patches (fx) | synth | C4-C6 | C5 | a power-up sound |
| power_down | patches (fx) | synth | C4-C6 | C5 | a power-down sound |
| riser_tone | patches (fx) | synth | C3-C5 | C4 | a tonal synthesizer riser |
| noise_sweep | patches (fx) | synth | C4-C6 | C5 | a white noise sweep |

The pads, hits and effects patches are finished sounds (`pad/*`, `braam/*`, `zap/laser` ...), not `note/*` designs.
A sustaining voice (an instrument that rings over a second, or a bell, pad, key or lead patch) keeps every note of a
figure at least 110 ms long, the last 1.6 times that: damped earlier it is heard as an electronic beep. The voices
other than the four real instruments, the bells and bowls above all, were judged weak by ear: they are for someone
making real music, which is rarely what an interface or a game needs.
