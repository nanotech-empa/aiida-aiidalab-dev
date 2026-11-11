"""Process-only regressions. Every Git/module/distribution fixture is temporary."""
import copy
from datetime import datetime, timedelta, timezone
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

SCRIPT=Path(os.environ.get('PREFLIGHT_SCRIPT',Path(__file__).parent/'latest-canonical/aiida-aiidalab-dev/scripts/release_preflight.py'))
if not SCRIPT.is_file():
    SCRIPT=Path(__file__).resolve().parents[1]/'aiida-aiidalab-dev/scripts/release_preflight.py'


class ReleasePreflightTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(prefix='release-preflight-fixture-')
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)
        self.canonical=self.root/'canonical';self.canonical.mkdir()
        self.runtime=self.root/'runtime';self.runtime.mkdir()
        pkg=self.canonical/'preflight_demo';pkg.mkdir()
        # Any accidental application import makes the check fail loudly.
        (pkg/'__init__.py').write_text('raise RuntimeError("Application module must never be imported")\n')
        (pkg/'feature.py').write_text('FEATURE = "current agreed implementation"\n')
        (self.canonical/'setup.cfg').write_text('[options]\ninstall_requires =\n    example-dependency @ https://example.invalid/current.whl\n')
        self.git('init','-q');self.git('add','.')
        self.git('-c','user.name=Fixture','-c','user.email=fixture@example.invalid','commit','-qm','Synthetic canonical source')
        self.commit=self.git('rev-parse','HEAD').strip()
        shutil.copytree(pkg,self.runtime/'preflight_demo')
        shutil.copy2(self.canonical/'setup.cfg',self.runtime/'setup.cfg')
        self.dist=self.runtime/'preflight_demo-1.0.dist-info';self.dist.mkdir()
        self.metadata('example-dependency @ https://example.invalid/current.whl')
        self.decisions={'schema':1,'name':'Synthetic agreed release','expires_utc':(datetime.now(timezone.utc)+timedelta(days=1)).isoformat(),'expected_items':['component#1'],'components':[{'id':'demo','decision':'include','required':True,'evidence':['Synthetic acceptance decision'],'items':[{'id':'component#1','decision':'include','required':True,'evidence':['Synthetic accepted PR']}],'canonical':{'repository':str(self.canonical),'commit':self.commit,'evidence':['Synthetic immutable commit']},'runtime_root':str(self.runtime),'source_patterns':['preflight_demo/*.py','setup.cfg'],'declaration':{'file':'setup.cfg'},'distribution':{'name':'preflight-demo','version':'1.0'},'imports':{'preflight_demo':str(self.runtime/'preflight_demo/__init__.py')}}]}

    def git(self,*args):
        return subprocess.run(['git','--no-optional-locks','-C',str(self.canonical),*args],check=True,capture_output=True,text=True).stdout

    def metadata(self,requirement):
        (self.dist/'METADATA').write_text('Metadata-Version: 2.1\nName: preflight-demo\nVersion: 1.0\nRequires-Dist: '+requirement+'\n')

    def invoke(self,operation,document,baseline=None,import_root=None,editable_finder=False):
        source=self.root/(operation+'-input.json');out=self.root/(operation+'-output.json')
        source.write_text(json.dumps(document))
        cmd=[sys.executable,'-B',str(SCRIPT),operation,str(source),'--output',str(out)]
        if baseline is not None:
            old=self.root/'previous.json';old.write_text(json.dumps(baseline));cmd+=['--baseline',str(old)]
        if editable_finder:
            prefix='import sys,runpy,importlib.util; '\
                'finder=type("EditableFinder",(),{"find_spec":lambda self,name,path=None,target=None: importlib.util.spec_from_file_location(name,'+repr(str(self.runtime/'preflight_demo/__init__.py'))+') if name=="preflight_demo" else None})(); '\
                'sys.meta_path.insert(0,finder); sys.argv=sys.argv[1:]; runpy.run_path(sys.argv[0],run_name="__main__")'
            cmd=[sys.executable,'-B','-c',prefix,*cmd[2:]]
        env=dict(os.environ,PYTHONPATH=str(import_root or self.runtime),PYTHONDONTWRITEBYTECODE='1')
        proc=subprocess.run(cmd,capture_output=True,text=True,env=env)
        return proc.returncode,json.loads(out.read_text())

    def manifest(self,decisions=None):
        if decisions is None:
            decisions=copy.deepcopy(self.decisions)
        for component in decisions['components']:
            if component['id']=='demo':
                component.setdefault('content_status','verified')
                for item in component.get('items',[]):
                    item.setdefault('content_status','verified')
        for component in decisions['components']:
            if component.get('declaration'):
                component['declaration'].setdefault('deployment','checkout')
        code,result=self.invoke('build',decisions or self.decisions)
        self.assertEqual(code,0,result)
        return result

    def assertFails(self,manifest,contains,**kw):
        code,result=self.invoke('check',manifest,**kw)
        self.assertNotEqual(code,0,result)
        self.assertIn(contains,'\n'.join(result['errors']))
        return result

    def test_matching_fixture_passes_without_importing_application(self):
        code,result=self.invoke('check',self.manifest())
        self.assertEqual(code,0,result)
        self.assertTrue(result['qualification_valid'])
        self.assertFalse(list(self.root.rglob('__pycache__')))

    def test_stale_source_fails(self):
        m=self.manifest();(self.runtime/'preflight_demo/feature.py').write_text('FEATURE = "old"\n')
        self.assertFails(m,'Missing/partial/different/unreviewed source')

    def test_missing_source_fails(self):
        m=self.manifest();(self.runtime/'preflight_demo/feature.py').unlink()
        self.assertFails(m,'Missing/partial/different/unreviewed source')

    def test_unreviewed_overlay_fails(self):
        m=self.manifest();p=self.runtime/'preflight_demo/feature.py';p.write_text(p.read_text()+'EXTRA=True\n')
        self.assertFails(m,'Missing/partial/different/unreviewed source')

    def test_untracked_module_fails(self):
        m=self.manifest();(self.runtime/'preflight_demo/unreviewed.py').write_text('EXTRA=True\n')
        self.assertFails(m,'Missing/partial/different/unreviewed source')

    def test_wrong_import_source_even_identical_bytes_fails(self):
        m=self.manifest();other=self.root/'shadow';shutil.copytree(self.runtime,other)
        self.assertFails(m,'Wrong imported source',import_root=other)

    def test_editable_meta_path_finder_resolves_without_import(self):
        empty=self.root/'empty';empty.mkdir()
        shutil.copytree(self.dist,empty/self.dist.name)
        code,r=self.invoke('check',self.manifest(),import_root=empty,editable_finder=True)
        self.assertEqual(code,0,r)

    def test_installed_metadata_pin_drift_fails_independently(self):
        m=self.manifest();self.metadata('example-dependency @ https://example.invalid/older.whl')
        r=self.assertFails(m,'Installed metadata differs from canonical declarations')
        self.assertEqual(r['components'][0]['file_discrepancies'],[])

    def test_checkout_declaration_drift_fails(self):
        m=self.manifest();(self.runtime/'setup.cfg').write_text('[options]\ninstall_requires=old-dependency\n')
        self.assertFails(m,'Missing/partial/different/unreviewed source')

    def test_checkout_declaration_checked_outside_source_patterns(self):
        d=copy.deepcopy(self.decisions);d['components'][0]['source_patterns']=['preflight_demo/*.py']
        m=self.manifest(d)
        self.assertIn('setup.cfg',m['components'][0]['files'])
        (self.runtime/'setup.cfg').write_text('[options]\ninstall_requires=old-dependency\n')
        self.assertFails(m,'Checkout declaration differs from canonical')

    def test_wheel_uses_canonical_declaration_without_checkout_file(self):
        d=copy.deepcopy(self.decisions);d['components'][0]['source_patterns']=['preflight_demo/*.py']
        d['components'][0]['declaration']['deployment']='wheel'
        m=self.manifest(d);(self.runtime/'setup.cfg').unlink()
        code,r=self.invoke('check',m);self.assertEqual(code,0,r)

    def test_held_only_empty_release_fails(self):
        d={'schema':1,'expected_items':[],'expires_utc':self.decisions['expires_utc'],'components':[{'id':'held-only','decision':'held','required':False,'evidence':['Synthetic hold'],'items':[]}]}
        m=self.manifest(d)
        r=self.assertFails(m,'Release has no included required component')
        self.assertIn('Missing/empty expected release scope inventory',r['errors'])

    def test_missing_scope_inventory_with_included_source_fails(self):
        d=copy.deepcopy(self.decisions);d.pop('expected_items')
        self.assertFails(self.manifest(d),'Missing/empty expected release scope inventory')

    def test_missing_required_item_content_proof_fails(self):
        m=self.manifest();m['components'][0]['items'][0].pop('content_status')
        self.assertFails(m,'Required item content is unverified')

    def test_version_drift_fails(self):
        m=self.manifest();m['components'][0]['distribution']['version']='2.0'
        self.assertFails(m,'Wrong installed distribution version')

    def test_installed_direct_url_pin_fails(self):
        d=copy.deepcopy(self.decisions);d['components'][0]['distribution']['direct_url_commit']=self.commit
        (self.dist/'direct_url.json').write_text(json.dumps({'vcs_info':{'commit_id':'0'*40}}))
        self.assertFails(self.manifest(d),'Wrong installed source pin')

    def test_wrong_checkout_head_fails(self):
        d=copy.deepcopy(self.decisions);d['components'][0]['expected_head']=self.commit
        self.assertFails(self.manifest(d),'Wrong checkout head')

    def test_required_uncertain_decision_fails(self):
        d=copy.deepcopy(self.decisions);d['components'][0]['decision']='uncertain'
        self.assertFails(self.manifest(d),'Required component is uncertain')

    def test_required_partial_content_fails(self):
        d=copy.deepcopy(self.decisions);d['components'][0]['content_status']='partial'
        self.assertFails(self.manifest(d),'Required component content is partial')

    def test_missing_content_proof_is_not_assumed_verified(self):
        m=self.manifest();m['components'][0].pop('content_status')
        self.assertFails(m,'Required component content is unverified')

    def test_held_deferred_frozen_are_explicit_and_not_inspected(self):
        d=copy.deepcopy(self.decisions)
        for decision in ['held','deferred','frozen']:
            d['components'].append({'id':decision,'decision':decision,'required':False,'evidence':['Explicit synthetic exclusion'],'runtime_root':'/must/not/be/read'})
        code,r=self.invoke('check',self.manifest(d));self.assertEqual(code,0,r)

    def test_missing_expected_pr_decision_fails(self):
        d=copy.deepcopy(self.decisions);d['expected_items'].append('component#2')
        self.assertFails(self.manifest(d),'Expected item component#2 has 0 decision rows')

    def test_duplicate_expected_pr_decision_fails(self):
        d=copy.deepcopy(self.decisions);d['components'][0]['items']*=2
        self.assertFails(self.manifest(d),'Expected item component#1 has 2 decision rows')

    def test_same_fingerprint_preserves_qualification(self):
        m=self.manifest();code,r=self.invoke('check',m);self.assertEqual(code,0,r)
        code,r2=self.invoke('check',m,baseline=r);self.assertEqual(code,0,r2)
        self.assertEqual(r['source_fingerprint'],r2['source_fingerprint'])

    def test_reviewed_new_source_invalidates_old_qualification(self):
        d=copy.deepcopy(self.decisions);m=self.manifest(d);_,old=self.invoke('check',m)
        p=self.runtime/'preflight_demo/feature.py';before=hashlib.sha256(p.read_bytes()).hexdigest();p.write_text('FEATURE = "new reviewed delta"\n')
        d['components'][0]['reviewed_overlays']=[{'file':'preflight_demo/feature.py','canonical_base':self.commit,'before_sha256':before,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'review':'Synthetic independent review'}]
        new=self.manifest(d);code,r=self.invoke('check',new);self.assertEqual(code,0,r)
        self.assertFails(new,'Prior qualification invalidated',baseline=old)

    def test_overlay_on_obsolete_base_is_rejected(self):
        d=copy.deepcopy(self.decisions);d['components'][0]['reviewed_overlays']=[{'file':'preflight_demo/feature.py','canonical_base':'0'*40,'before_sha256':'0'*64,'sha256':'1'*64,'review':'Synthetic review'}]
        d['components'][0]['declaration']['deployment']='checkout'
        code,r=self.invoke('build',d);self.assertNotEqual(code,0);self.assertIn('Overlay lacks current canonical base',str(r))

    def test_expected_files_cannot_be_blessed_from_installed_bytes(self):
        m=self.manifest();p=self.runtime/'preflight_demo/feature.py';p.write_text('FEATURE="stale blessed snapshot"\n')
        m['files']={};m['components'][0]['files']['preflight_demo/feature.py']=hashlib.sha256(p.read_bytes()).hexdigest()
        self.assertFails(m,'Manifest expectations differ from canonical source')

    def test_builder_reads_canonical_commit_not_dirty_checkout(self):
        before=self.manifest()['components'][0]['files']
        (self.canonical/'preflight_demo/feature.py').write_text('FEATURE="uncommitted change"\n')
        self.assertEqual(before,self.manifest()['components'][0]['files'])

    def test_expired_canonical_evidence_fails(self):
        d=copy.deepcopy(self.decisions);d['expires_utc']='2000-01-01T00:00:00+00:00'
        self.assertFails(self.manifest(d),'Canonical decision/source evidence expired')


if __name__=='__main__':
    unittest.main()
