"""Preserve original URL strings. Never interpret a missing capture as a match."""
import hashlib
import re
import unicodedata
from datetime import datetime
from urllib.parse import parse_qsl, urlsplit, unquote

# Public query fields reviewed for this collection. Expand only after human review.
PARAMS = {'p', 'station_id', 'hl', 'SrtT', 'idxno', 'query', 'rn_search_flag',
          'state', 'city', 'category', 'lang', 'page', 'sort', 'filter', 'region'}
FILTERS = {'station_id', 'state', 'query', 'city', 'category', 'filter', 'region'}

def params(url):
    return [dict(name=k, value=v) for k,v in parse_qsl(
        urlsplit(url).query, keep_blank_values=True, errors='strict')]

def public_url(url):
    p = urlsplit(url)
    if (p.scheme not in ('http','https') or not p.hostname or p.username is not None
            or p.password is not None or p.fragment or '#' in url or '\\' in url
            or re.search(r'[\s\x00-\x1f]',url) or re.search(r'%(?![a-fA-F0-9]{2})',url)
            or re.search(r'[@\x00-\x1f]',unquote(url))):
        raise ValueError('URL needs manual privacy review')
    for item in params(url):
        if item['name'] not in PARAMS or len(item['value'])>100 or re.search(
            r'[?&#;=]|(?:token|secret|password|signature|session_id)',item['value'],re.I):
            raise ValueError('Unreviewed query parameter or value')
    return url

def without_query(url):
    stem, sep, frag = url.partition('#')
    return stem.partition('?')[0] + sep + frag

def fingerprint(text):
    if not isinstance(text,str) or not text.strip():
        raise ValueError('No readable rendered text')
    clean=' '.join(unicodedata.normalize('NFC',text).split())
    return hashlib.sha256(clean.encode('utf8')).hexdigest()

def observation(cited_url):
    public_url(cited_url)
    query=params(cited_url)
    return dict(cited_url=cited_url, landing_url=None, query_parameters=query,
                filter_parameters=[x for x in query if x['name'] in FILTERS],
                observed_at_utc=None, context=None, rendered_sha256=None,
                cited_render_sha256=None, content_differs=None,
                control_url=without_query(cited_url) if query else None,
                control_landing_url=None, control_sha256=None,
                filter_differs=None, status='unobserved')

def capture(cited_url, landing_url, utc, context, rendered_text, *,
            cited_text=None, control_landing_url=None, control_text=None):
    """Use only readable snapshots from a matched observation session."""
    r=observation(cited_url)
    if not utc.endswith('Z') or not context.strip():
        raise ValueError('UTC time and session context required')
    datetime.fromisoformat(utc[:-1]+'+00:00')
    r.update(landing_url=public_url(landing_url), observed_at_utc=utc,
             context=context, rendered_sha256=fingerprint(rendered_text), status='observed')
    if cited_text is not None:
        r['cited_render_sha256']=fingerprint(cited_text)
        r['content_differs']=r['cited_render_sha256']!=r['rendered_sha256']
    if control_landing_url is not None or control_text is not None:
        if not r['control_url'] or not control_landing_url or not control_text:
            raise ValueError('Incomplete control observation')
        r['control_landing_url']=public_url(control_landing_url)
        r['control_sha256']=fingerprint(control_text)
        r['filter_differs']=r['control_sha256']!=r['rendered_sha256']
    return r

def validate(r):
    expected=observation(r['cited_url'])
    if set(expected)!=set(r):raise ValueError('Unexpected URL observation fields')
    for name in ('query_parameters','filter_parameters','control_url'):
        if r[name]!=expected[name]:raise ValueError('Incorrect derived field '+name)
    if r['status']=='unobserved':
        if r!=expected:raise ValueError('Invented historical observation')
        return
    if r['status']!='observed':raise ValueError('Unknown status')
    public_url(r['landing_url'])
    if not r['observed_at_utc'].endswith('Z') or not r['context'].strip():
        raise ValueError('Missing observation context')
    datetime.fromisoformat(r['observed_at_utc'][:-1]+'+00:00')
    if not re.fullmatch('[a-f0-9]{64}',r['rendered_sha256'] or ''):
        raise ValueError('Invalid landing hash')
    if r['control_landing_url'] is not None:
        public_url(r['control_landing_url'])
        if not r['control_url']:raise ValueError('Unexpected control')
    if (r['control_landing_url'] is None)!=(r['control_sha256'] is None):
        raise ValueError('Incomplete control')
    for h,flag in [('cited_render_sha256','content_differs'),('control_sha256','filter_differs')]:
        if r[h] is not None and not re.fullmatch('[a-f0-9]{64}',r[h]):
            raise ValueError('Invalid comparison hash')
        expected_flag=None if r[h] is None else r[h]!=r['rendered_sha256']
        if r[flag] is not expected_flag:raise ValueError('Incorrect difference flag')
