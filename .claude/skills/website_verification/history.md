# Website Verification History

The rules in SKILL.md come from real defects found while verifying
production websites — each rule exists because the defect it prevents
actually shipped once.

## What the method caught

- A header that looked fine at 1440px while the nav squeezed into two lines
  at 980px — the reason every check renders at 980px, 1440px and 390px.
- Loop code that never auto-started and sat on the finished state until
  Play was pressed — the reason behavior is proved by timing, never by
  grepping code.
- A build that claimed motion from CSS durations while the client saw no
  animations at all — the reason a motion claim needs a scroll-through video
  or mid-animation frames.
- A header shrink from 66px to 60px that was measured and claimed but
  invisible on the client's phone, while a 76px to 48px shrink reads clearly
  — the reason a size change must be large enough to see.
- A logo shipped from old work that the client caught, fixed by proving the
  correct logo byte-identical by sha256 — the reason logos are verified by
  hash on the live files.
- A publish check that returned a count of 0 for the new footer text with a
  nonzero exit while the message still claimed the footer was live — the
  reason the live check output is read before anything is announced live.
- Screenshots captured about 30 minutes before a new build went out, used
  to judge that build — the reason a screenshot's capture time is checked
  against the build it claims to show.
- A push killed mid-call, where the live check showed the old page still
  served — the reason an interrupted push is verified from the live site
  before any retry.
- A full-website-view PDF built from the old live build after the client
  asked for the current website — the reason the PDF is built from the
  version the client named as current.
- Footers re-derived from the reference and twice rejected as changed, while
  a transplant of the exact approved footer block passed — the reason a
  same-to-same order transplants the exact block and proves it with a diff.
- A stylesheet linked after `</style>` that lost every tie-rule and crushed
  content lists into tall cards — the reason an override stylesheet is
  linked last, immediately before `</head>`, and proved by computed styles.
- A footer strip with zero changed pixels until its SVG was inlined, because
  Chrome does not run CSS animations inside an SVG loaded as an image.
- A font match settled by rendering four candidate fonts side by side with
  crops of the reference text and comparing letterforms, never by guessing
  from a name.
