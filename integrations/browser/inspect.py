"""Explicit local browser probe; use only with authorized, disposable test data."""
import argparse,json,sys,hashlib
from pathlib import Path
from urllib.parse import urlsplit

def inspect(url,out,widths,executable=None):
    from playwright.sync_api import sync_playwright
    u=urlsplit(url)
    if u.scheme not in {'http','https'} or u.hostname not in {'localhost','127.0.0.1','::1'} or u.username or u.password:raise ValueError('only local test URLs supported')
    out=Path(out);out.mkdir(parents=True,exist_ok=False); results=[]
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=executable)
        try:
            for width in widths:
                ctx=browser.new_context(viewport={'width':width,'height':900},reduced_motion='reduce',service_workers='block',accept_downloads=False)
                # Restrict browser requests to the explicit local origin; not a sandbox boundary.
                ctx.route('**/*',lambda r:r.continue_() if urlsplit(r.request.url).netloc==u.netloc and urlsplit(r.request.url).scheme==u.scheme else r.abort())
                page=ctx.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)[:500])); response=page.goto(url,wait_until='load',timeout=15000)
                page.evaluate('() => document.fonts.ready'); metrics=page.evaluate('''() => ({viewport:document.documentElement.clientWidth,scrollWidth:document.documentElement.scrollWidth,title:document.title, missingAlt:[...document.images].filter(x=>!x.hasAttribute('alt')).length})''')
                file=out/f'{width}.png';page.screenshot(path=str(file),animations='disabled',timeout=10000)
                results.append({'width':width,'http_status':response.status if response else None,'metrics':metrics,'overflow_px':max(0,metrics['scrollWidth']-metrics['viewport']),'page_errors':errors,'screenshot':file.name,'sha256':hashlib.sha256(file.read_bytes()).hexdigest()});ctx.close()
        finally:browser.close()
    report={'observations':results,'note':'Static sampled Chromium viewport observations only; overflow may be intentional. No accessibility conformance, native or functional verdict.'};(out/'observations.json').write_text(json.dumps(report,indent=2));return report
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('url');p.add_argument('out');p.add_argument('--widths',nargs='+',type=int,default=[320,390,768,1024,1440]);p.add_argument('--executable');a=p.parse_args()
    if not a.widths or len(set(a.widths))!=len(a.widths) or any(w<240 or w>3840 for w in a.widths):p.error('unique widths 240–3840')
    try:print(json.dumps(inspect(a.url,a.out,a.widths,a.executable),indent=2))
    except Exception as e:print(json.dumps({'verdict':'UNVERIFIED','error':str(e)}));sys.exit(1)
