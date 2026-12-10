"""Offline Chromium demonstration only. Storage is simulated (opaque about:blank origin)."""
import argparse,sys,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'engine'))
from visual42 import strict_json,new_output,write_json,sha
from token43 import compile_contract

def run(out,executable=None):
    from playwright.sync_api import sync_playwright
    out=new_output(out);contract=strict_json(ROOT/'fixtures/tokens43/contract.json');c=compile_contract(contract)
    controller=(ROOT/'integrations/theme43/theme-controller.js').read_text();component=(ROOT/'fixtures/tokens43/good/src/button.css').read_text()
    # Offline fixture with actual theme CSS and adapter; mock localStorage because set_content has opaque origin.
    html='''<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="color-scheme" content="light dark"><script>
    let savedTheme = 'system'; Object.defineProperty(window, 'localStorage', {value: {getItem: () => savedTheme, setItem: (key, value) => { savedTheme = value; }}});
    </script><script>'''+controller+'''</script><style>'''+c['css']+component+'''
    body { background:var(--fi-semantic-color-surface); color:var(--fi-semantic-color-text); font-family:var(--fi-semantic-font-ui); padding:var(--fi-semantic-space-large); }
    h1 { font-size:var(--fi-semantic-font-size-body); font-weight:var(--fi-semantic-font-weight-emphasis); }
    </style></head><body><h1>Préférences d’affichage</h1><label for="theme">Thème</label><select id="theme"><option>system</option><option>light</option><option>dark</option></select><p><button class="button fi-label">Enregistrer</button></p><script>document.getElementById('theme').addEventListener('change',event=>window.appTheme.setPreference(event.target.value));</script></body></html>'''
    results=[];artifacts=[];browser_version=None;error=None
    def rgb(h):return 'rgb('+', '.join(str(int(h[i:i+2],16)) for i in (1,3,5))+')'
    def add(id,actual,expected):results.append({'id':id,'actual':actual,'expected':expected,'status':'PASS' if actual==expected else 'FAIL'})
    try:
        with sync_playwright() as pw:
            browser=pw.chromium.launch(executable_path=executable,timeout=10000)
            browser_version=browser.version
            context=browser.new_context(viewport={'width':390,'height':500},color_scheme='light',offline=True,service_workers='block',reduced_motion='reduce')
            context.route('**/*',lambda route:route.abort())
            page=context.new_page();page.set_content(html,wait_until='load',timeout=10000)
            def check_mode(id,expected):
                page.wait_for_function("expected => document.documentElement.dataset.resolvedTheme === expected",arg=expected,timeout=3000)
                vals=c['resolved'][expected];actual=page.evaluate("() => ({theme:document.documentElement.dataset.resolvedTheme,scheme:getComputedStyle(document.documentElement).colorScheme,surface:getComputedStyle(document.body).backgroundColor,text:getComputedStyle(document.body).color,button:getComputedStyle(document.querySelector('button')).backgroundColor,label:getComputedStyle(document.querySelector('button')).color,font:getComputedStyle(document.querySelector('button')).fontSize,weight:getComputedStyle(document.querySelector('button')).fontWeight})")
                want={'theme':expected,'scheme':expected,'surface':rgb(vals['semantic.color.surface']),'text':rgb(vals['semantic.color.text']),'button':rgb(vals['semantic.color.action']),'label':rgb(vals['semantic.color.on-action']),'font':'14px','weight':'600'}
                add(id,actual,want)
                filename=id+'.png';page.screenshot(path=str(out/filename),animations='disabled');artifacts.append({'file':filename,'sha256':sha((out/filename).read_bytes())})
            check_mode('system-light','light');page.emulate_media(color_scheme='dark');check_mode('system-dark','dark')
            page.locator('#theme').select_option('light');check_mode('explicit-light','light');add('stored-preference-mock',page.evaluate('savedTheme'),'light')
            page.emulate_media(color_scheme='light');page.emulate_media(color_scheme='dark');check_mode('explicit-light-overrides-os','light')
            page.locator('#theme').select_option('dark');page.emulate_media(color_scheme='light');check_mode('explicit-dark-overrides-os','dark')
            page.locator('#theme').select_option('system');check_mode('back-to-system','light');add('stored-system-mock',page.evaluate('savedTheme'),'system')
            page.evaluate("window.dispatchEvent(new StorageEvent('storage',{key:'app-theme-preference',newValue:'dark'}))");check_mode('cross-tab-event-simulated','dark')
            page.evaluate("window.dispatchEvent(new StorageEvent('storage',{key:'app-theme-preference',newValue:'invalid'}))");check_mode('invalid-storage-falls-back','light')
            context.close();browser.close()
    except Exception as e:error=type(e).__name__+': '+str(e)[:400]
    result={'verdict':'UNVERIFIED' if error else 'FAIL' if any(r['status']=='FAIL' for r in results) else 'FIXTURE_PASS','browser':browser_version,'results':results,'artifacts':artifacts,'error':error,'scope':'Autonomous offline HTML fixture, actual computed CSS and media emulation. Storage and cross-tab event simulated. No live application, first-paint/SSR or real persistence verification.'};write_json(out/'report.json',result);return result
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('out');p.add_argument('--executable');a=p.parse_args();r=run(a.out,a.executable);print(json.dumps(r,indent=2));sys.exit(0 if r['verdict']=='FIXTURE_PASS' else 1)
