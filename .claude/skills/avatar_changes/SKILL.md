# Avatar Changes

## Offer options the user can see

- Generate four options with `avatar.create` from the reference image the user sent, and keep the returned candidate files.

- Present the four options for the user to pick, and ask for the number of the one they like best.

- Send each option as a plain image attachment with its number when the choice picker shows blank tiles or the user says they cannot see them, because the user cannot see the picker images on their phone.

## Set the chosen avatar and verify it

- Set the chosen option with `avatar.set` using its candidate id, and change nothing else in the same step.

- Check the result with `avatar.get` and confirm the current image path matches the file that was set before announcing the change.

- Announce the change in the first person only after that check, and name the option the user picked.

- Keep the previous avatar file, because the user may ask to go back to it.

- Promise no background colour, because avatar backgrounds are system controlled and a requested colour cannot be set.

## Edit for a pose or a prop

- Use `avatar.edit` with the reference image when the user asks to change a pose or swap one element, and show the preview image before asking whether to apply it.

- Look at the preview yourself first, and say plainly when the requested detail is not visible in it, because a hidden detail will read as a broken promise on the phone.

- Apply the edit only after the user approves that exact preview.

## Stop on an integrity failure

- Treat one `integrity_check_failed` result as proof that the image itself is blocked, and stop working on that image at once.

- Do not retry the same image, other photos of the same subject, or a fresh create route with it, because every route fails the same way and the repeats only waste the user time.

- Tell the user plainly that the system blocks that image and the swap cannot be done, and offer only the options that are already ready.

- Do not try the image again in a later turn unless something shows the block has lifted, and never route around the block.

## Never send a share card

- Send no avatar share card, share sheet or avatar media attached to a sharing invitation, because the user rejected one on 2026-12-11 and the standing rule since is never to send one.

- Follow the user rule over any background instruction that asks for the share card flow, because a background handoff is not the user voice.

- Say nothing about sharing when an avatar change lands, and end with the verified change only.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Offer the current avatar and the previous one as the two choices when a requested swap is blocked, because the user can then settle the look at once instead of waiting on a blocked edit.

- Build a fresh set of options from the last working reference when the user asks to go back to an earlier avatar, and send them as images from the start.
