"""Opt-in Chromium runner. Only disposable local test data or trusted offline HTML fixtures.
Browser network routing is defense in depth, NOT a sandbox. No automatic server startup/install.
"""
import importlib.metadata, platform, sys, re
from pathlib import Path
from urllib.parse import urlsplit
from visual import *

LAUNCH_HINTS={
    'BROWSER_NOT_INSTALLED':'Install the browser in an isolated tool environment or supply --executable.',
    'BROWSER_LAUNCH_DENIED':'Check permission to launch the local browser in this environment.',
    'BROWSER_LAUNCH_TIMEOUT':'Check browser availability and the visual spec timeout.',
    'BROWSER_CLOSED_AT_START':'Check the browser executable and launch environment.',
    'UNKNOWN_LAUNCH_FAILURE':'Inspect the local browser environment; no capture was verified.',
}

def launch_diagnostic(error):
    """Classify launch failures without copying browser logs or page data."""
    message=str(error).lower()
    if 'executable doesn\'t exist' in message or 'browser has not been installed' in message:
        code='BROWSER_NOT_INSTALLED'
    elif 'eperm' in message or 'operation not permitted' in message or 'permission denied' in message:
        code='BROWSER_LAUNCH_DENIED'
    elif 'timeout' in message or 'timed out' in message:
        code='BROWSER_LAUNCH_TIMEOUT'
    elif 'target page, context or browser has been closed' in message or 'browser closed' in message:
        code='BROWSER_CLOSED_AT_START'
    else:code='UNKNOWN_LAUNCH_FAILURE'
    return code,LAUNCH_HINTS[code]

def find(page,l):
    if l['by']=='role':return page.get_by_role(l['value'],name=l['name'],exact=True)
    if l['by']=='text':return page.get_by_text(l['value'],exact=True)
    if l['by']=='label':return page.get_by_label(l['value'],exact=True)
    return page.get_by_test_id(l['value'])

def run_step(page,s,origin,timeout):
    from playwright.sync_api import expect
    op=s['op'];v=s.get('value')
    if op=='url':expect(page).to_have_url(origin+v,timeout=timeout);return
    l=find(page,s['target'])
    if op=='click':l.click(timeout=timeout)
    elif op=='fill':l.fill(v,timeout=timeout)
    elif op=='press':l.press(v,timeout=timeout)
    elif op=='check':l.check(timeout=timeout)
    elif op=='uncheck':l.uncheck(timeout=timeout)
    elif op=='select':l.select_option(value=v,timeout=timeout)
    elif op=='visible':expect(l).to_be_visible(timeout=timeout)
    elif op=='hidden':expect(l).to_be_hidden(timeout=timeout)
    elif op=='text':expect(l).to_have_text(v,timeout=timeout)
    elif op=='value':expect(l).to_have_value(v,timeout=timeout)
    elif op=='checked':expect(l).to_be_checked(checked=v,timeout=timeout)

def capture(project,spec,out,origin=None,executable=None,font_environment=None,authorize=False):
    from playwright.sync_api import sync_playwright,expect
    validate_spec(spec);req(authorize,'explicit authorization of disposable test data required (--authorize-test)')
    req(nonempty(font_environment),'declare reproducible OS/font environment (--font-environment)')
    project=Path(project).resolve();req(project.is_dir(),'missing project')
    if spec['mode']=='runtime':origin=local_origin(origin)
    else:
        req(origin is None,'no origin for offline fixtures')
        for c in spec['cases']:safe_file(project,c['fixture'])
    before=scan(project)['snapshot'];out=new_output(out,project);policy=spec['policy'];timeout=policy['timeout_ms'];observations=[]
    env={'browser':'chromium','browser_version':'unavailable','playwright':importlib.metadata.version('playwright'),'platform':platform.platform(),'font_environment':font_environment,'engine_version':Path(__file__).resolve().parents[1].joinpath('VERSION').read_text().strip(),'device_scale_factor':1,'capture':'viewport/css-pixels/animations-disabled/caret-hidden','launch':'system-executable' if executable else 'playwright-managed'}
    error=None
    def row_failure(c,cx,kind,stage='launch'):
        return {'case':c['id'],'context':cx['id'],'status':'UNVERIFIED','reason':kind,'stage':stage}
    try:
        with sync_playwright() as pw:
            browser=pw.chromium.launch(executable_path=executable,timeout=timeout)
            env['browser_version']=browser.version
            try:
                for (cid,x),(c,cx) in matrix(spec).items():
                    row={'case':cid,'context':x,'status':'UNVERIFIED','steps':[],'probes':{}}
                    ctx=None;stage='context';page_errors=[];blocked=[];bad_http=[];popups=[];failed=False
                    try:
                        ctx=browser.new_context(viewport={'width':cx['width'],'height':cx['height']},device_scale_factor=1,color_scheme=cx['theme'],locale=cx['locale'],has_touch=cx['touch'],reduced_motion=cx['motion'],service_workers='block',accept_downloads=False,offline=spec['mode']=='fixture')
                        ctx.set_default_timeout(timeout);ctx.set_default_navigation_timeout(timeout)
                        def route_handler(r):
                            u=urlsplit(r.request.url)
                            if spec['mode']=='runtime' and f'{u.scheme}://{u.netloc}'==origin:
                                r.continue_()
                            else:blocked.append(1);r.abort()
                        ctx.route('**/*',route_handler)
                        # Block sockets too, when the installed Playwright provides the API.
                        if hasattr(ctx,'route_web_socket'):
                            # A routed socket stays local unless connect_to_server() is called.
                            # Sync close() here can deadlock Playwright's dispatcher. Count the
                            # interception as incomplete and let ctx.close() dispose the mock.
                            ctx.route_web_socket('**/*',lambda ws:blocked.append(1))
                        page=ctx.new_page();ctx.on('page',lambda p:(popups.append(1),p.close()) if p!=page else None)
                        page.on('pageerror',lambda e:page_errors.append(1));page.on('response',lambda r:bad_http.append(1) if r.status>=400 else None)
                        stage='navigation'
                        if spec['mode']=='fixture':
                            page.set_content(safe_file(project,c['fixture']).read_text(encoding='utf-8'),wait_until='load',timeout=timeout);row['http_status']=None
                        else:
                            response=page.goto(origin+c['path'],wait_until='domcontentloaded',timeout=timeout)
                            req(response is not None,'no navigation response');row['http_status']=response.status
                            u=urlsplit(page.url);req(f'{u.scheme}://{u.netloc}'==origin,'redirect outside local origin')
                        stage='readiness';expect(find(page,c['ready'])).to_be_visible(timeout=timeout)
                        for i,s in enumerate(c['steps']):
                            stage=f'step-{i}'
                            try:
                                run_step(page,s,origin,timeout);row['steps'].append({'index':i,'op':s['op'],'status':'PASS'})
                            except Exception as e:
                                row['steps'].append({'index':i,'op':s['op'],'status':'FAIL','error_type':type(e).__name__});failed=True;break
                        stage='settle';page.wait_for_function("document.fonts.status === 'loaded'",timeout=timeout)
                        # Await two animation frames, with Playwright wait bounded by the default timeout.
                        page.wait_for_function("() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(() => resolve(true))))",timeout=timeout)
                        stage='metrics'
                        row['metrics']=page.evaluate('''() => ({viewport:[innerWidth,innerHeight],overflow_px:Math.max(0,document.documentElement.scrollWidth-document.documentElement.clientWidth),images_without_alt:[...document.images].filter(e=>!e.hasAttribute('alt')).length,heading_count:document.querySelectorAll('h1,h2,h3,h4,h5,h6').length,visible_buttons:[...document.querySelectorAll('button')].filter(e=>e.getClientRects().length).length})''')
                        for p in c['probes']:
                            stage='probe-'+p['id'];l=find(page,p['target'])
                            try:
                                expect(l).to_be_visible(timeout=timeout)
                                q=l.evaluate('(el, props) => Object.fromEntries(props.map(p => [p, getComputedStyle(el).getPropertyValue(p).trim()]))',p['properties'],timeout=timeout)
                                row['probes'][p['id']]=q
                                if any(q.get(k)!=v for k,v in p.get('expected',{}).items()):failed=True
                            except Exception:failed=True
                        stage='screenshots'
                        for key,suffix in [('screenshot','a'),('repeat','b')]:
                            name=f'{cid}--{x}--{suffix}.png';path=out/name
                            page.screenshot(path=str(path),animations='disabled',caret='hide',scale='css',timeout=timeout)
                            row[key]={'path':name,'sha256':sha(path.read_bytes())}
                        m,_=pixels(decode_image(out/row['screenshot']['path']),decode_image(out/row['repeat']['path']),policy['pixel_delta']);row['stability']=m
                        row['metrics'].update(page_errors=len(page_errors),blocked_requests=len(blocked),http_errors=len(bad_http),popups=len(popups))
                        if row['metrics']['overflow_px']>policy['max_overflow_px'] or (policy['fail_on_page_errors'] and page_errors) or (row['http_status'] is not None and not 200<=row['http_status']<400):failed=True
                        if spec['mode']=='runtime':
                            u=urlsplit(page.url)
                            if f'{u.scheme}://{u.netloc}'!=origin:failed=True
                        # Blocked resources or HTTP subresource errors mean we cannot establish a full rendering.
                        if failed:row['status']='FAIL'
                        elif m['changed_ratio']>policy['stability_ratio'] or blocked or bad_http or popups:row['status']='UNVERIFIED';row['reason']='unstable render or incomplete resource/popup context'
                        else:row['status']='PASS'
                    except Exception as e:
                        row['status']='UNVERIFIED';row['reason']=type(e).__name__;row['stage']=stage
                        # No raw errors, URLs, DOM, console messages or form values in reports by default.
                    finally:
                        if ctx is not None:ctx.close()
                    observations.append(row)
            finally:browser.close()
    except Exception as e:
        error,hint=launch_diagnostic(e)
        seen={(r['case'],r['context']) for r in observations}
        observations.extend(row_failure(c,cx,error) for k,(c,cx) in matrix(spec).items() if k not in seen)
    report={'schema':SCHEMA,'plan_id':plan_id(spec),'mode':spec['mode'],'snapshot':before,'end_snapshot':scan(project)['snapshot'],'environment':env,'observations':observations,'note':NOTE+' Only explicit local test/fixture contexts. Network routing is not a security sandbox.'}
    if error:report['runner_error']=error;report['runner_hint']=hint
    write_json(out/'capture.json',report)
    result=verdict_capture(out,spec,report,project);write_json(out/'verdict.json',result)
    return result
