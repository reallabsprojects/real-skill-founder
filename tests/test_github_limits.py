import io
import sys
import unittest
from email.message import Message
from pathlib import Path
from unittest.mock import patch
from urllib.error import HTTPError

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'real-skill-founder/scripts'))
import packs
import rsf

def response(code, body=b'{}', **headers):
    msg=Message()
    for key,value in headers.items():
        msg[key.replace('_','-')]=str(value)
    return HTTPError('https://api.github.com/test',code,'test',msg,io.BytesIO(body))

class GitHubLimits(unittest.TestCase):
    def assert_response(self, failure, error, expected):
        with patch.object(rsf,'build_opener') as opener:
            opener.return_value.open.side_effect=error
            with self.assertRaises(failure) as raised:
                rsf.api('/test')
            self.assertIn(expected,str(raised.exception))
            self.assertNotIn('private-payload',str(raised.exception))
            opener.return_value.open.assert_called_once()
            return raised.exception

    def test_primary_403(self):
        self.assert_response(rsf.RateLimited,response(403,X_RateLimit_Remaining=0,X_RateLimit_Reset=1800000000),'UTC')

    def test_secondary_403(self):
        self.assert_response(rsf.RateLimited,response(403,Retry_After=90),'90 seconds')
        self.assert_response(rsf.RateLimited,response(403,b'{"message":"secondary rate limit: private-payload"}'),'one minute')

    def test_429_without_header(self):
        self.assert_response(rsf.RateLimited,response(429),'one minute')

    def test_nonrate_403_not_reported_as_limit(self):
        err=self.assert_response(rsf.Failure,response(403,b'{"message":"private-payload"}'),'refused access')
        self.assertNotIsInstance(err,rsf.RateLimited)

    def test_stop_after_rate_limit_inside_repository(self):
        with patch.object(rsf,'api',return_value={'items':[{'private':False,'full_name':'owner/one'},{'private':False,'full_name':'owner/two'}]}), patch.object(rsf,'list_tree',side_effect=rsf.RateLimited('wait')) as tree:
            with self.assertRaises(rsf.RateLimited): rsf.inspect_candidates('frontend',2)
            tree.assert_called_once()

    def test_pack_defers_other_requests(self):
        with patch.object(rsf,'inspect_candidates',side_effect=rsf.RateLimited('wait')) as inspect:
            result=packs.build(rsf,'React design',online=True,max_gaps=3)
        inspect.assert_called_once()
        self.assertEqual([x['status'] for x in result['shortlist']],['rate limited','deferred','deferred'])
        self.assertEqual(result['installation'],'none; review each selected package and approve separately')
