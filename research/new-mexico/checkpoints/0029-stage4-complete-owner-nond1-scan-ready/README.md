# New Mexico — Stage 4 COMPLETE (owner NON_D1 scan ready)

The unchanged permanent Stage 4 command on protected main `0e5da26f5d8144c172e12984ace82161ee6462ad` returned exit 0 and produced the full, canonical 16-member closeout ZIP. All four gates PASS: authoring preflight, parent-semantic comparison, six-file research-check and Stage 4 package QA.

Recover the original durable Stage 4 closeout archive by concatenating numbered part files and decompressing the xz transport:

```bash
cat transport-parts/stage4-checkpoint.zip.xz.part* | xz -dc > new-mexico-stage4-complete-checkpoint.zip
sha256sum new-mexico-stage4-complete-checkpoint.zip
```

Expected exact ZIP SHA-256: `7a6c80d3cee3822a7bc95878db4726085f07c4b0ba5f9cccd6d0fcd777665ef2` (2185678 bytes). Every part also has separate Git object SHA, SHA-256 and byte size in `transport-manifest.json`.

All **2,891** accepted games and **156** accepted postseason sites are preserved. The status of **113** early HOME physical-venue uncertainties is already researched and published only as explicitly documented exception. The Stage 4 package has **986** opponent-label rows and **61** venue rows.

**Stage 5 owner NON_D1 sanity scan has NOT begun or been approved.** The complete owner-scan CSV and markdown are inside the recovered closeout ZIP: **93 identities / 373 games**. The next owner's explicit `Proceed` opens only that Stage 5 sanity-scan boundary; Stage 6 and Research Freeze are not authorized.

Research base: `242370fc551fd749c157c74d92917ddfafbe40e0`.
Research predecessor (checkpoint 0028): `68414565b0e78b5ba40b278940b800aac89e3a7f`.
Tooling PR: https://github.com/pollackelliott/college-basketball-history/pull/744
