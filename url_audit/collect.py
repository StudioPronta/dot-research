"""Private, interactive capture for a reviewed public URL. No batch navigation."""
import json
from datetime import datetime, timezone
from .record import capture, public_url, without_query, params

def read_page(page, requested):
    response=page.goto(requested,wait_until='domcontentloaded',timeout=30000)
    if response is None or not response.ok:
        raise ValueError('Page unavailable. Leave observation unknown.')
    print('Check the page for errors, consent walls, sign-in or incomplete listings.')
    if input('Is the public content fully visible? [y/N] ').lower()!='y':
        raise ValueError('Unverified page. Leave observation unknown.')
    url=public_url(page.url)
    text=page.locator('body').inner_text(timeout=5000)
    if page.url!=url:raise ValueError('Page changed during capture')
    return url,text

def main():
    from playwright.sync_api import sync_playwright, Error
    url=public_url(input('Exact reviewed public citation URL: ').strip())
    locale=input('Browser locale, e.g. en-US: ').strip()
    country=input('Observation country code: ').strip()
    if not locale or not country:raise ValueError('Missing observation context')
    with sync_playwright() as pw:
        browser=pw.chromium.launch(headless=False)
        session=browser.new_context(locale=locale,accept_downloads=False)
        page=session.new_page()
        landing,text=read_page(page,url)
        utc=datetime.now(timezone.utc).isoformat().replace('+00:00','Z')
        options={}
        if input('Compare with an independently saved, matched cited-page body text? [y/N] ')=='y':
            from pathlib import Path
            options['cited_text']=Path(input('Local UTF-8 snapshot path: ')).read_text(encoding='utf8')
        if params(url) and input('Open the query-free control in this session? [y/N] ')=='y':
            try:
                control,body=read_page(page,without_query(url))
            except (ValueError,Error):
                print('Control unavailable. Leaving comparison unknown.')
            else:
                options.update(control_landing_url=control,control_text=body)
        row=capture(url,landing,utc,f'Chromium {browser.version} / {locale} / {country}',
                    text,**options)
        browser.close()
    print(json.dumps(row,ensure_ascii=False))

if __name__=='__main__':main()
