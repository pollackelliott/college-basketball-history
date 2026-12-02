"""Exact frozen-artifact applicability for the principal-home chronology policy.

An old research_base_sha, a school key, a missing declaration, or a claimed
legacy flag is never sufficient. Only the authenticated archive digest and
matching workflow/school/base can preserve an already accepted legacy Freeze.
This is tooling policy, not a shared basketball identity registry.
"""
from __future__ import annotations

import re

SHA40 = re.compile(r"[0-9a-f]{40}\Z")
SHA64 = re.compile(r"[0-9a-f]{64}\Z")
ORDINARY = "ORDINARY_RESEARCH"
EXPANSION = "ALL_HISTORY_EXPANSION"

# Positive evidence recovered from immutable accepted Research checkpoints.
# This inventory is incomplete until the Control Center cutover census is
# reconciled. Do not merge the candidate policy before that census is complete.
LEGACY_FREEZES = (
    {
        "workflow_kind": ORDINARY,
        "school_key": "air-force",
        "research_base_sha": "3f5a15458aa468347e56e669327d6fe4c9c6ee69",
        "zip_sha256": "28e5c2c520358cbf1c3e6dc9cabc996c24d057f63a35cb76f942e315e0f6b76a",
        "freeze_commit_sha": "6a80fd57435a939709b9e4695b9d099c1a52b0fe",
        "manifest_path": "research/air-force/freeze/0059-research-frozen/freeze-manifest.json",
        "manifest_blob_sha": "cf63ec131bb1d9ae9227e2536b5e382d02b926c9",
    },
    {
        "workflow_kind": ORDINARY,
        "school_key": "new-mexico",
        "research_base_sha": "242370fc551fd749c157c74d92917ddfafbe40e0",
        "zip_sha256": "72392219e7adb8298dd79787040d2a266826f3dee9be124a499b63a1b582510f",
        "freeze_commit_sha": "ec2945fd85e6ebded5b3ae2ae1e6edc7fc1834cd",
        "manifest_path": "research/new-mexico/checkpoints/0032-stage7-research-frozen/research-freeze-manifest.json",
        "manifest_blob_sha": "bec9f8fd0c3e65a40b7c0a4b836cd1ab6059c385",
    },
    # Control census at sequence 851: 11 consumed expansion Phase 0 requests,
    # each with matching successor and fresh exact-tree/repository PASS.
    # The Miami transactions share one immutable archive, so list it once.
    # These are positive historical authorities, not a final cutover census.
    {
        "workflow_kind": EXPANSION,
        "school_key": "george-mason",
        "research_base_sha": "df73675852ec5a43dfac50da0ee06d8bcabf8832",
        "zip_sha256": "bd3d550907b8d761eb7000c1f5d934f24d5a3c96b47e054d49a173c5e1295236",
        "control_commit_sha": "475360e7a6ed3fe6d5d395b644ed149d2fc26169",
        "phase0_authorities": (
            {
                "request_id": "george-mason-expansion-phase0-0001",
                "request_blob_sha": "3dd1b12659be6a1d08fdfbaff49acf3855abe56d",
                "successor_blob_sha": "e3f675011047370a10931227ec8091284ed78092",
                "verification_blob_sha": "f54aa6a665b65768b13edc0a6c5987fc78e17143",
                "transport_commit_sha": "f259a2f8fd3f4e02bc388ee95d285df719d6e0c2",
            },
        ),
    },
    {
        "workflow_kind": EXPANSION,
        "school_key": "vcu",
        "research_base_sha": "df73675852ec5a43dfac50da0ee06d8bcabf8832",
        "zip_sha256": "00e9a95396eb4ca4aafcfd51243edd68872723db16249b5c4ca633b3ea485dc9",
        "control_commit_sha": "475360e7a6ed3fe6d5d395b644ed149d2fc26169",
        "phase0_authorities": (
            {
                "request_id": "vcu-expansion-phase0-0001",
                "request_blob_sha": "f8649394ccad20d7f65702a725b82d15f959f63c",
                "successor_blob_sha": "67d6e0f12c9742d0cd630208d813947a950d09ef",
                "verification_blob_sha": "733d1ccd80fe004a3a00b5c9930127587540ba64",
                "transport_commit_sha": "2ca469a132f4eb1ab0f805a62bcc35c7f4a9b02d",
            },
        ),
    },
    {
        "workflow_kind": EXPANSION,
        "school_key": "arizona-state",
        "research_base_sha": "df73675852ec5a43dfac50da0ee06d8bcabf8832",
        "zip_sha256": "71a05250b4d57c31429255c3d31444046df1341dddc1814a80cda5315846bfb4",
        "control_commit_sha": "475360e7a6ed3fe6d5d395b644ed149d2fc26169",
        "phase0_authorities": (
            {
                "request_id": "arizona-state-expansion-phase0-0003",
                "request_blob_sha": "0d33dcb151f4b1a3b313bbb89aeb0435c412d012",
                "successor_blob_sha": "949d0f839c73cb423401f86c1886f4a8d1d14b9e",
                "verification_blob_sha": "755ba09fe296660a3c3bb9783116b91c6d2be210",
                "transport_commit_sha": "ec688f2e5394846deb41826e560fc64c1a4c4f26",
            },
        ),
    },
    {
        "workflow_kind": EXPANSION,
        "school_key": "houston",
        "research_base_sha": "419c78df7ca4c30df501657c079445d0bb7cbdee",
        "zip_sha256": "c837f231ac12bbca1fa90a66c5d5571912370068af3d86811298922389cadee2",
        "control_commit_sha": "475360e7a6ed3fe6d5d395b644ed149d2fc26169",
        "phase0_authorities": (
            {
                "request_id": "houston-expansion-phase0-0004",
                "request_blob_sha": "3aef83adb98a29951846a22ad99669b1519b1ccb",
                "successor_blob_sha": "224e5bdef5c04e73509f7b0f2317da4f6de8c44c",
                "verification_blob_sha": "5f9d46f39ab7ab365e20966eabdd9eaa9cd70014",
                "transport_commit_sha": "f93dcb2e2121be8c09b5e900aee8acc2c9cc08f9",
            },
        ),
    },
    {
        "workflow_kind": EXPANSION,
        "school_key": "ucf",
        "research_base_sha": "4682d528bf62eee1ad9cd3d8114663882cb78bdf",
        "zip_sha256": "2e226ad65cd5191c7ebfa9507c56e54c52313070facc123455185244cc32c0e0",
        "control_commit_sha": "475360e7a6ed3fe6d5d395b644ed149d2fc26169",
        "phase0_authorities": (
            {
                "request_id": "ucf-expansion-phase0-0003",
                "request_blob_sha": "936452ee170cdb8bc6f050369ea955aa7e54568d",
                "successor_blob_sha": "cef4ae543a7f728890433d0b5e522abc59595763",
                "verification_blob_sha": "2f917ec7318683f527a1f41e193a816a128bc62d",
                "transport_commit_sha": "2a4685ec8d5d5fa4cc8881522d306e13b5bdbc2e",
            },
        ),
    },
    {
        "workflow_kind": EXPANSION,
        "school_key": "kentucky",
        "research_base_sha": "c028c1ea1e6d3cef59e465106aa0cedd9e649998",
        "zip_sha256": "0514392ebcd8d007ac9d3b217663ca932bf0cc31ed9d29a1074d646fd6845dcf",
        "control_commit_sha": "475360e7a6ed3fe6d5d395b644ed149d2fc26169",
        "phase0_authorities": (
            {
                "request_id": "kentucky-expansion-phase0-0003",
                "request_blob_sha": "a5959fcbec76e6a35c71bb80ca70108104176e6a",
                "successor_blob_sha": "54cb932ee4d8c1350054a7d47ac919b2aafaf1b6",
                "verification_blob_sha": "dfa70acbe7c7181b2e2db16d5cdb613f79c15f9b",
                "transport_commit_sha": "0911896b18bb5a3f952a611fc50b4cac2434eb15",
            },
        ),
    },
    {
        "workflow_kind": EXPANSION,
        "school_key": "miami",
        "research_base_sha": "33af595fcae2a17664379638f89ce64c2e63be08",
        "zip_sha256": "a2bda215915a929b31aab4a9df798aef92a015805d3ac737fa458344d5b4baeb",
        "control_commit_sha": "475360e7a6ed3fe6d5d395b644ed149d2fc26169",
        "phase0_authorities": (
            {
                "request_id": "miami-expansion-phase0-0005",
                "request_blob_sha": "9e25bcea5a7bcc54d713d0a92ef8e72cdcd9523d",
                "successor_blob_sha": "a52bfb663a113e107e6c3d7823d5823beef821f3",
                "verification_blob_sha": "1f281826c1829a2d27b7060a7006ff2a611a797c",
                "transport_commit_sha": "3bcdf01e732f67e0a253fcce36ca803af7dcbb44",
            },
            {
                "request_id": "miami-expansion-phase0-0006",
                "request_blob_sha": "997efe4ff3495ce3e3db701b3b9b03e4b388533b",
                "successor_blob_sha": "ac6a22b8cd9fa10320bd7a2404c0807da5c963bb",
                "verification_blob_sha": "792356e7a127e56692e02d35f6f61037e7db22de",
                "transport_commit_sha": "9ebf1617d4511f9d81fc0468257ae4d0215f22bc",
            },
        ),
    },
    {
        "workflow_kind": EXPANSION,
        "school_key": "florida-state",
        "research_base_sha": "c028c1ea1e6d3cef59e465106aa0cedd9e649998",
        "zip_sha256": "a3bf09395a060da2de803fdc56bc68709edd1b5952feba1c923e04c070cc3af1",
        "control_commit_sha": "475360e7a6ed3fe6d5d395b644ed149d2fc26169",
        "phase0_authorities": (
            {
                "request_id": "florida-state-expansion-phase0-0003",
                "request_blob_sha": "f40f4b104b3fc518e1bb73e461e6665fd49db3a8",
                "successor_blob_sha": "ec36811c8e41e357413031f7863c8fddf92e746a",
                "verification_blob_sha": "c9cae3764daffb58b45932d14afb8ffd9c53c707",
                "transport_commit_sha": "9e235c2b7ddd297043f435d8a56be22658e7d64a",
            },
        ),
    },
    {
        "workflow_kind": EXPANSION,
        "school_key": "hawai-i",
        "research_base_sha": "2f6a0d7525cff222cfec0f286ed8e1c456707a54",
        "zip_sha256": "b41c303904d0baf21c7935d8111852f12501ceb5efc416e8fc60dcd56b42d54d",
        "control_commit_sha": "475360e7a6ed3fe6d5d395b644ed149d2fc26169",
        "phase0_authorities": (
            {
                "request_id": "hawai-i-expansion-phase0-0003",
                "request_blob_sha": "f76782d25812df4559009d4d7c8be3817949d1b3",
                "successor_blob_sha": "0182b7cd16b60090b793c747c18cbc13741caa72",
                "verification_blob_sha": "4f0423829309691b46fc81c987c4be6fadd8850d",
                "transport_commit_sha": "6ba19a936f60fe53153fa1273050b62eabca20c7",
            },
        ),
    },
    {
        "workflow_kind": EXPANSION,
        "school_key": "uc-davis",
        "research_base_sha": "2f6a0d7525cff222cfec0f286ed8e1c456707a54",
        "zip_sha256": "1cd62fa8d817413a6911e37d9a93293177b3a7a4b2bbc9348349bf31827dc22f",
        "control_commit_sha": "475360e7a6ed3fe6d5d395b644ed149d2fc26169",
        "phase0_authorities": (
            {
                "request_id": "uc-davis-expansion-phase0-0004",
                "request_blob_sha": "d2b6bb1690e61910bed9b479e40911aa7da31e00",
                "successor_blob_sha": "c15dbc2dd67f3bd1dfe28913903a42d643a695f0",
                "verification_blob_sha": "927e9ecb9d199add4fbfa5ec002755ae900fe0cb",
                "transport_commit_sha": "a5320150cf2a86e2d996e34d6573bb6d26647e1a",
            },
        ),
    },
)


def chronology_applicability(*, school_key, workflow_kind, actual_zip_sha256=None,
                             research_base_sha=None):
    """Determine policy from authenticated bytes, never from declaration contents.

    The caller must compute actual_zip_sha256 from the actual immutable archive.
    An unpacked directory/new authoring run has no archive lineage exemption.
    A known digest presented under another school/workflow/base is a conflict.
    """
    if workflow_kind not in {ORDINARY, EXPANSION}:
        raise ValueError("invalid chronology workflow kind")
    if not isinstance(school_key, str) or not school_key.strip():
        raise ValueError("chronology applicability requires school key")
    if research_base_sha is not None and (not isinstance(research_base_sha, str)
            or not SHA40.fullmatch(research_base_sha)):
        raise ValueError("invalid chronology applicability Research base SHA")
    if actual_zip_sha256 is not None and (not isinstance(actual_zip_sha256, str)
            or not SHA64.fullmatch(actual_zip_sha256)):
        raise ValueError("invalid chronology applicability archive SHA-256")
    matches = [entry for entry in LEGACY_FREEZES
               if entry["zip_sha256"] == actual_zip_sha256]
    if len(matches) > 1:
        raise ValueError("ambiguous legacy Freeze authority")
    if matches:
        entry = matches[0]
        if (entry["school_key"] != school_key or entry["workflow_kind"] != workflow_kind
                or (research_base_sha is not None and entry["research_base_sha"] != research_base_sha)):
            raise ValueError("legacy Freeze lineage conflict")
        return {"status": "AUTHENTICATED_LEGACY_FREEZE", "accounting_required": False,
                "research_base_sha": entry["research_base_sha"], "authority": dict(entry)}
    return {"status": "CURRENT_CHRONOLOGY_CONTRACT", "accounting_required": True,
            "research_base_sha": research_base_sha, "authority": None}
