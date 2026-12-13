import sys,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'real-skill-founder/scripts'))
import rsf, bridge, packs
class BridgePack(unittest.TestCase):
    def test_local_pack(self):
        with patch.object(rsf,'inspect_candidates') as search:
            result=packs.build(rsf,'React design',max_gaps=2); self.assertEqual(len(result['shortlist']),2); search.assert_not_called()
    def test_generic_only(self):
        with patch.object(rsf,'inspect_candidates',return_value={'candidates':[],'incomplete':False,'skipped':[]}) as search:
            packs.build(rsf,'React secret-project-code',online=True,max_gaps=1); self.assertEqual(search.call_args.args,('frontend development',2))
    def test_bridge_no_network(self):
        with tempfile.TemporaryDirectory() as d:
            analyze,inventory,recommend=bridge.operations(Path(d),'codex'); self.assertTrue(analyze('React')['domains']); self.assertEqual(inventory()['skills'],[])
            with self.assertRaises(rsf.Failure): recommend('frontend development')
    def test_bridge_curated(self):
        with tempfile.TemporaryDirectory() as d:
            _,_,recommend=bridge.operations(Path(d),'codex',True)
            with self.assertRaises(rsf.Failure): recommend('private data')
            with patch.object(rsf,'inspect_candidates',return_value={}) as search: recommend('frontend development'); search.assert_called_once_with('frontend development',2)
