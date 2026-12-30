# Mascot Cutout Repair

## Build the clean cutout

- Run plain rembg on the original image without alpha matting, because matting leaves background alpha at or above 128 and breaks the hole logic that follows.

- Apply an alpha ramp that maps alpha below 40 to 0 and alpha above 215 to 255, so soft edges become clean edges.

- Rebuild the RGBA image with RGB taken from the original file and alpha taken from the rembg result, so eaten eye regions keep their original colour.

## Fill interior holes and fix eye tint

- Label transparent components with `scipy.ndimage.label` and set every component that does not touch the border to alpha 255, because interior holes are eaten subject parts rather than real background.

- Force alpha to 255 over iris discs, because semi alpha between 130 and 200 over an eye tints it purple on bright backgrounds.

- Never use `ImageDraw.floodfill` for hole filling, because it silently no-ops on this Pillow version and leaves the defect in place.

## Remove gap blobs

- Sample a studio background colour from a corner of the original image and measure Manhattan distance for pixels inside a hand measured box around the gap.

- Set alpha to 0 for opaque pixels inside that box whose colour is within distance 90 of the sampled background colour, because gap blobs are leftover background trapped between arm and torso.

- Measure the box from the original pixels first, because guessing the box from the composite misses the blob or cuts real subject.

## Verify on magenta before use

- Composite every finished cutout on a solid magenta background and look at it before any scene uses it, because dark backgrounds hide the defects that bright scenes reveal.

- Locate defects with a cyan fraction grid overlay on the magenta composite, because eyeballing fractions misses small holes and halos.

- Fix and re verify any cutout that shows an interior hole, an eye tint, a halo piece or a gap blob, and only then place it in a reel or page.

## Check every mascot asset before packaging

- View every image yourself before it goes into a package or a message, because filenames and folder names are not proof of what an image shows.

- Never pick mascot assets from a filename search alone, because the arena package was built from filenames and shipped a purple dinosaur as the mascot poses and an orange dinosaur as the logo, and Alyy caught both.

- Include only the verified gold cheetah in any mascot package, and say plainly when a pose or model the user asks for is not available, instead of filling the gap with another character.

- Name the wrong package versions and tell the user to delete them, because the wrong files stay usable until they are named.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Generate the mascot on a flat studio background when you control the source, because a clean source needs less repair than a busy one.

- Keep the original file beside every cutout, because rebuilding RGB from the original is the step that saves eaten eyes.
