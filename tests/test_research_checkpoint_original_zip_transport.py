"""Regression coverage for exact manifested-root Stage 3B ZIP transport."""
import hashlib
import io
import json
import subprocess
import sys
import tempfile
import unittest
import warnings
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from research_checkpoint_directory_transport import (
    ORIGINAL_TRANSPORT_MANIFEST, ORIGINAL_ZIP_KIND, materialize, original_zip_identity, sha256,
)
from research_stage4_runner import input_identity

BASE = 'a' * 40
MAIN = 'b' * 40
DIRECTORY = 'research/example/original'
SCHOOL = 'example'


def encoded(value):
    return (json.dumps(value, sort_keys=True) + '\n').encode()


def blob_id(raw):
    return hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()


def original(status_changes=None, manifest_changes=None, *, extra=None, duplicate=False, current_root=False, legacy_root=False):
    ledger = b'research_game_id,game_date\nEXAMPLE-1,1950-01-01\n'
    ledger_name = ('stage3b-working-ledger.csv' if current_root else
                   'stage3b-ledger.csv' if legacy_root else 'structured-stage3b-ledger.csv')
    status_name = 'stage3b-status.json' if current_root or legacy_root else 'stage3b-status-0040.json'
    manifest_name = 'checkpoint-manifest.json' if current_root else 'manifest.json'
    prefix = 'legacy/' if legacy_root else ''
    status = {'stage': 'STAGE_3B', 'status': 'COMPLETE', 'stage3b_complete': True,
              'stage4_started': False, 'school_key': SCHOOL, 'research_base_sha': BASE,
              'workflow_kind': 'ALL_HISTORY_EXPANSION',
              'authoritative_working_ledger': {'path': ledger_name, 'sha256': sha256(ledger)}}
    status.update(status_changes or {})
    members = {ledger_name: ledger, status_name: encoded(status),
               'nested/accepted-evidence.bin': b'\x00\x80\xff\x01'}
    inner = {'school_key': SCHOOL, 'research_base_sha': BASE,
             'files': {name: {'size': len(data), 'sha256': sha256(data)} for name, data in members.items()}}
    inner.update(manifest_changes or {})
    inner_raw = encoded(inner)
    stream = io.BytesIO()
    # Deliberately noncanonical ordering, timestamps, compression and binary content.
    with zipfile.ZipFile(stream, 'w') as z:
        for i, (name, data) in enumerate(list(members.items()) + [(manifest_name, inner_raw)]):
            info = zipfile.ZipInfo(prefix + name, (2025, 3, 4, 5, 6, 8 + i * 2))
            info.compress_type = zipfile.ZIP_DEFLATED if i % 2 else zipfile.ZIP_STORED
            z.writestr(info, data)
        if extra:
            z.writestr(extra, b'unmanifested')
        if duplicate:
            with warnings.catch_warnings():
                warnings.simplefilter('ignore', UserWarning)
                z.writestr('nested/accepted-evidence.bin', b'other')
    return stream.getvalue(), sha256(inner_raw)


def wrapper(data, original_manifest_sha):
    parts = {f'parts/{i:06d}.bin': data[start:start + 113]
             for i, start in enumerate(range(0, len(data), 113))}
    manifest = {'transport_kind': ORIGINAL_ZIP_KIND, 'school_key': SCHOOL, 'research_base_sha': BASE,
                'checkpoint_sha256': sha256(data), 'checkpoint_bytes': len(data),
                'original_manifest_sha256': original_manifest_sha,
                'files': {n: {'bytes': len(b), 'sha256': sha256(b)} for n, b in parts.items()}}
    return manifest, parts


class OriginalZipTransportTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.repo = self.root / 'repo'
        self.repo.mkdir()
        self.git('init', '-q')
        self.git('config', 'user.email', 'test@example.invalid')
        self.git('config', 'user.name', 'Test')
        self.data, self.inner_digest = original()
        self.manifest, self.parts = wrapper(self.data, self.inner_digest)

    def git(self, *args):
        return subprocess.check_output(['git', '-C', str(self.repo), *args]).decode().strip()

    def store(self, manifest=None, parts=None):
        m = encoded(self.manifest if manifest is None else manifest)
        directory = self.repo / DIRECTORY
        directory.mkdir(parents=True, exist_ok=True)
        (directory / 'checkpoint-manifest.json').write_bytes(m)
        for name, data in (self.parts if parts is None else parts).items():
            path = directory / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        self.git('add', '.')
        self.git('commit', '-qm', 'transport')
        commit = self.git('rev-parse', 'HEAD')
        return commit, blob_id(m)

    def request(self, commit, blob):
        return {'validation_mode': 'STAGE4_AUTHOR', 'protected_main_sha': MAIN,
                'runtime_sha': MAIN, 'research_base_sha': BASE, 'checkpoint_commit': commit,
                'checkpoint_path': DIRECTORY, 'manifest_blob_sha': blob,
                'checkpoint_sha256': sha256(self.data), 'school_key': SCHOOL}

    def verify(self, data=None, manifest=None):
        raw = encoded(self.manifest if manifest is None else manifest)
        return original_zip_identity(self.data if data is None else data, raw, commit='c' * 40,
                                     directory=DIRECTORY, manifest_blob=blob_id(raw))

    def test_exact_git_roundtrip_and_independent_input_identity(self):
        commit, blob = self.store()
        out = self.root / 'out'
        proof = materialize(self.repo, commit, DIRECTORY, blob, out)
        self.assertEqual(proof['manifested_members'], 3)
        self.assertEqual(proof['zip_members'], 4)
        self.assertEqual((out / 'stage3b-checkpoint.zip').read_bytes(), self.data)
        self.assertEqual((out / ORIGINAL_TRANSPORT_MANIFEST).read_bytes(), encoded(self.manifest))
        req = self.request(commit, blob)
        (out / 'request.json').write_bytes(encoded(req))
        parent, manifest = input_identity(req, out)
        self.assertEqual(parent.read_bytes(), self.data)
        self.assertEqual(manifest['workflow_kind'], 'ALL_HISTORY_EXPANSION')
        # The independent verifier refuses a changed proof even when the ZIP is unchanged.
        proof['manifested_members'] = 2
        (out / 'checkpoint-transport.json').write_bytes(encoded(proof))
        with self.assertRaisesRegex(ValueError, 'transport proof mismatch'):
            input_identity(req, out)

    def test_current_root_exact_git_roundtrip_and_independent_input_identity(self):
        self.data, self.inner_digest = original(current_root=True)
        self.manifest, self.parts = wrapper(self.data, self.inner_digest)
        self.test_exact_git_roundtrip_and_independent_input_identity()

    def test_current_root_retains_terminal_and_member_guards(self):
        for changes, extra, error in (({'stage3b_complete': False}, None, 'not exact terminal'),
                                       ({}, 'unlisted.bin', 'manifest population mismatch')):
            with self.subTest(changes=changes, extra=extra):
                data, digest = original(changes, current_root=True, extra=extra)
                m, _ = wrapper(data, digest)
                with self.assertRaisesRegex(ValueError, error):
                    self.verify(data, m)

    def test_legacy_directory_not_admitted_by_root_transport(self):
        data, digest = original(legacy_root=True)
        m, _ = wrapper(data, digest)
        with self.assertRaisesRegex(ValueError, 'requires manifested root authority'):
            self.verify(data, m)

    def test_missing_part_or_extra_git_member_rejected(self):
        parts = dict(self.parts)
        parts.pop(next(iter(parts)))
        parts['parts/999999.bin'] = b'extra'
        c, b = self.store(parts=parts)
        with self.assertRaisesRegex(ValueError, 'manifest/tree member mismatch'):
            materialize(self.repo, c, DIRECTORY, b, self.root / 'out')

    def test_changed_git_part_rejected(self):
        parts = dict(self.parts)
        first = next(iter(parts))
        parts[first] = b'X' + parts[first][1:]
        c, b = self.store(parts=parts)
        with self.assertRaisesRegex(ValueError, 'manifest member integrity mismatch'):
            materialize(self.repo, c, DIRECTORY, b, self.root / 'out')

    def test_wrong_original_digest_and_part_order_rejected(self):
        m = dict(self.manifest, checkpoint_sha256='0' * 64)
        with self.assertRaisesRegex(ValueError, 'ZIP hash/size mismatch'):
            self.verify(manifest=m)
        m = dict(self.manifest, files=dict(self.manifest['files']))
        a, b = list(m['files'])[:2]
        m['files'][a], m['files'][b] = m['files'][b], m['files'][a]
        with self.assertRaisesRegex(ValueError, 'part hash/size mismatch'):
            self.verify(manifest=m)

    def test_wrong_inner_manifest_digest_and_wrong_school_rejected(self):
        with self.assertRaisesRegex(ValueError, 'checkpoint manifest hash mismatch'):
            self.verify(manifest=dict(self.manifest, original_manifest_sha256='0' * 64))
        with self.assertRaisesRegex(ValueError, 'not exact terminal Stage 3B authority'):
            self.verify(manifest=dict(self.manifest, school_key='other'))

    def test_unmanifested_member_and_duplicate_rejected(self):
        for options, error in (({'extra': 'unlisted.bin'}, 'manifest population mismatch'),
                               ({'duplicate': True}, 'invalid original ZIP members')):
            with self.subTest(options=options):
                data, digest = original(**options)
                m, _ = wrapper(data, digest)
                with self.assertRaisesRegex(ValueError, error):
                    self.verify(data, m)

    def test_preflight_ready_is_not_terminal_authority(self):
        data, digest = original({'status': 'STAGE3B_PREFLIGHT_READY', 'stage3b_complete': False})
        m, _ = wrapper(data, digest)
        with self.assertRaisesRegex(ValueError, 'not exact terminal Stage 3B authority'):
            self.verify(data, m)

    def test_exact_manifest_blob_required(self):
        c, _ = self.store()
        with self.assertRaisesRegex(ValueError, 'manifest blob mismatch'):
            materialize(self.repo, c, DIRECTORY, '0' * 40, self.root / 'out')


if __name__ == '__main__':
    unittest.main()
