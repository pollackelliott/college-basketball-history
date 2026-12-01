# Fresno State — Stage 3A-0 exact input transport boundary

**State: STAGE_3A0_EXECUTION_ENVIRONMENT_UNAVAILABLE; Stage 3A-0 NOT COMPLETE.** This is a recoverable execution environment fault, not a historical or data blocker. No Stage 3A-0 census/queue was generated or represented as verified. Research Stage 2 checkpoint 0049 remains COMPLETE and unchanged.

Authenticated protected main: `ee0cf100ea4a634a72dd03c564864f7039770e7f`.
Research parent: `375ebde4952758bbbd594462fef739ed4bd799a6`.
Immutable research base: `087ac5dedc65780b65b7ae8d61e239d2033e2eea`.
Authoritative Stage 2 ledger Git blob: `af6384edd83f9885f27b85b30f8863fab313e2e2`, 462146 bytes, 1011 games, 0 unresolved opponents.

Permanent-tool transport succeeded: GitHub Actions [run #46559223412](https://github.com/pollackelliott/college-basketball-history/actions/runs/46559223412), exact artifact `research-stage3a0-tool-ee0cf100ea4a634a72dd03c564864f7039770e7f`, artifact ID `15445770100`, ZIP SHA-256 `b87a2855320b9b8a5573dd038bb2129defe5330ad9c301f3bae2cf57faf2525f`. The unchanged `tools/research_stage3a0_portable.py verify` returned `COMPLETE`, zero defects. Extracted permanent tool/dependency Git blob SHA1 match authenticated main (`17afe677c8a107935afb72f86b0eb0023f2ad76b` and `98874d4ca599887eb5535af27fec5d6c0c8c4973`).

Blocker: the authenticated GitHub connector retrieved the exact structured Stage 2 ledger, but the read-only execution container could not reach raw GitHub (DNS blocked, direct connection unavailable) and GitHub browsing/URL download was disabled. The reusable exact-tool artifact intentionally carries no school data; the checkpoint file was not an attached or mounted container file. No approved direct-file materialization of the exact 462146-byte ledger was available. The tool must not be run against a conversationally reconstructed or truncated substitute.

**Recovery unit:** transport this one authenticated exact Git blob into execution filesystem, verify Git blob SHA, execute the existing permanent `research_stage3a0.py` on that complete ledger with the exact main SHA; verify the tool status and independently preserve all emitted queues/status/manifest. Do not launch new school-specific Actions workflow, restart Stage 2, reopen historical research, infer site tokens, or begin Stage 3A-1. Owner decision required: NONE. Current stage remains incomplete.
