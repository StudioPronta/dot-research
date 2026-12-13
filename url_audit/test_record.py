import unittest
from .record import observation,capture,validate,fingerprint,public_url,without_query

class Audit(unittest.TestCase):
    url='https://example.org/a?station_id=1&station_id=2&hl=en'
    args=(url,'https://example.org/b','2026-12-13T10:00:00Z','test','Station results')
    def test_unknown(self):
        r=observation(self.url)
        validate(r)
        self.assertEqual(len(r['filter_parameters']),2)
        self.assertEqual(r['cited_url'],self.url)
        self.assertIsNone(r['content_differs'])
        self.assertIsNone(r['landing_url'])
        with self.assertRaises(ValueError):validate(dict(r,filter_differs=False))
    def test_redirect(self):
        r=capture(*self.args)
        validate(r)
        self.assertIsNone(r['content_differs'])
        self.assertNotEqual(r['landing_url'],r['cited_url'])
    def test_comparisons(self):
        r=capture(*self.args,cited_text='Station   results',
                  control_landing_url='https://example.org/a',control_text='All results')
        validate(r)
        self.assertFalse(r['content_differs'])
        self.assertTrue(r['filter_differs'])
        with self.assertRaises(ValueError):validate(dict(r,filter_differs=False))
        self.assertTrue(capture(*self.args,cited_text='Earlier results')['content_differs'])
    def test_unicode(self):
        self.assertEqual(fingerprint('café'),fingerprint('cafe\u0301'))
        self.assertEqual(without_query('https://x.test/a?x=1#b'),'https://x.test/a#b')
        with self.assertRaises(ValueError):fingerprint('  ')
    def test_privacy(self):
        for x in ('https://name:pw@example.org','https://x.test/?secret=1',
                  'https://x.test/?query=user%40example.org','https://x.test/#key'):
            with self.assertRaises(ValueError):public_url(x)
