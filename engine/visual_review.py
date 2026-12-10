"""Visual review aids and explicit approval contracts. No model invocation."""
from visual import *

def packet(spec,capture_root,out,before_root=None):
    from PIL import Image,ImageDraw,ImageOps
    root=Path(capture_root);r=strict_json(root/'capture.json');items,missing=validate_capture(root,spec,r)
    overall=verdict_capture(root,spec,r)['verdict'];prev=None;before_items={}
    if before_root is not None:
        prev=strict_json(Path(before_root)/'capture.json');before_items,_=validate_capture(before_root,spec,prev)
        req(prev['environment']==r['environment'],'incompatible review environments')
    out=new_output(out);entries=[];max_cols=3 if prev else 1
    for key in sorted(matrix(spec)):
        row=items.get(key,{});prior=before_items.get(key,{});cx=matrix(spec)[key][1]
        entry={'case':key[0],'context':key[1],'status':row.get('status','MISSING'),'review':'UNVERIFIED','browser_color_scheme':cx['theme'],'application_theme':'UNVERIFIED','files':{}}
        if row.get('status') in {'PASS','FAIL'}:
            pics=[];after=decode_image(artifact(root,row['screenshot']))
            if prior.get('status') in {'PASS','FAIL'}:
                before=decode_image(artifact(before_root,prior['screenshot']));m,mask=pixels(before,after,spec['policy']['pixel_delta']);entry['pixel_comparison']=m
                pics.append(('Before',Image.fromarray(before)))
                pics.append(('After',Image.fromarray(after)))
                if mask is not None:
                    import numpy as np
                    heat=(after.astype(np.float32)*.45+255*.55).astype(np.uint8);heat[mask]=[220,35,55];pics.append(('Changed pixels',Image.fromarray(heat)))
            else:pics.append(('After',Image.fromarray(after)))
            w,h=640,560;im=Image.new('RGB',(w*len(pics),h+48),'#f1f3f5');d=ImageDraw.Draw(im)
            d.text((14,10),f'{key[0]} / {key[1]} | observation: {entry["status"]} | suite: {overall}',fill='#172b4d')
            for i,(label,img) in enumerate(pics):
                d.text((i*w+14,32),label,fill='#172b4d');img.thumbnail((w-28,h-18));im.paste(img,(i*w+(w-img.width)//2,48+(h-img.height)//2))
            filename=f'{key[0]}--{key[1]}--review.png';im.save(out/filename);entry['files']['contact_sheet']={'path':filename,'sha256':sha((out/filename).read_bytes())}
            # A full-resolution screenshot is necessary for inspection; do not rely on thumbnails.
            filename=f'{key[0]}--{key[1]}--full.png';(out/filename).write_bytes(artifact(root,row['screenshot']).read_bytes());entry['files']['after_full']={'path':filename,'sha256':sha((out/filename).read_bytes())}
        entries.append(entry)
    similar=[]
    for (cid,x),(case,cx) in matrix(spec).items():
        row=items.get((cid,x),{})
        if row.get('status')!='PASS':continue
        for (other_id,y),(other_case,other_cx) in matrix(spec).items():
            if other_id!=cid or y<=x or other_cx['theme']==cx['theme'] or (other_cx['width'],other_cx['height'])!=(cx['width'],cx['height']):continue
            other=items.get((other_id,y),{})
            if other.get('status')=='PASS' and row['screenshot']['sha256']==other['screenshot']['sha256']:
                similar.append({'case':cid,'contexts':[x,y],'observation':'Identical image under different browser color schemes; application theme may intentionally ignore the OS preference.'})
    result={'schema':SCHEMA,'plan_id':plan_id(spec),'snapshot':r['snapshot'],'mode':spec['mode'],'environment':r['environment'],'overall_verdict':overall,'entries':entries,'browser_color_scheme_similarity':similar,'theme_note':'Browser color scheme is an environment setting, not proof of the application Light/Dark/System preference; use theme-runtime mapping and computed-style probes.','review_protocol':'Inspect full resolution, identify task, screen, state and precise issue; cite evidence, record impact and proposed fix. No automatic visual grade. '+NOTE}
    write_json(out/'packet.json',result)
    return result

def evidence_refs(spec,capture_root):
    root=Path(capture_root);r=strict_json(root/'capture.json');items,_=validate_capture(root,spec,r)
    req(spec['mode']=='runtime','fixture renders must not be passed off as actual application evidence')
    req(r['snapshot']==r['end_snapshot'],'stale evidence')
    out={};env=json.dumps(r['environment'],sort_keys=True)
    for key,(c,cx) in matrix(spec).items():
        x=items.get(key,{})
        if x.get('status')!='PASS':continue
        out['visual-'+key[0]+'-'+key[1]]={**x['screenshot'],'kind':'render','method':'visual engineering local Chromium viewport capture; review required','context':{'platform':'web','screen':c['screen'],'state':c['state'],'environment':env,'width_css_px':cx['width'],'height_css_px':cx['height']}}
    return {'snapshot':r['snapshot'],'plan_id':r['plan_id'],'evidence':out,'note':'Relative to capture directory. Only references for runtime captures; merge after verifying freshness and actual task context. No criterion auto-passed.'}

def mapping_check(mapping,registry,index):
    """Offline cross-reference integrity of an explicitly exported Figma ID map, registry and Storybook index."""
    fields(mapping,{'schema','entries','figma_export_revision'})
    req(mapping['schema']=='fi.mapping' and nonempty(mapping['figma_export_revision']),'missing export revision')
    regs=registry['components'];req(isinstance(regs,list),'bad registry');names=[r['name'] for r in regs];req(all(nonempty(n) for n in names) and unique(names),'duplicate/invalid registry names')
    stories=index['entries'];req(isinstance(stories,dict),'bad story index')
    entries=mapping['entries'];req(isinstance(entries,list) and entries,'mapping entries required');ids=[];errors=[]
    for e in entries:
        fields(e,{'figma_component_key','code_component','story_ids','owner','revision'})
        req(all(nonempty(e[k]) for k in ('figma_component_key','code_component','owner','revision')) and isinstance(e['story_ids'],list) and e['story_ids'] and all(nonempty(i) for i in e['story_ids']) and unique(e['story_ids']),'invalid mapping entry')
        ids.append(e['figma_component_key'])
        if e['revision']!=mapping['figma_export_revision']:errors.append({'component':e['code_component'],'kind':'stale-export-reference'})
        if e['code_component'] not in names:errors.append({'component':e['code_component'],'kind':'missing-code-registry-entry'})
        for story in e['story_ids']:
            if stories.get(story,{}).get('type')!='story':errors.append({'component':e['code_component'],'kind':'missing-story','story_id':story})
    req(unique(ids),'duplicate Figma component keys')
    return {'verdict':'FAIL' if errors else 'REFERENCE_CHECK_PASS','errors':errors,'mapped_entries':len(entries),'note':'Offline reference integrity only. Figma export truth, code behavior, token/variant equivalence and live synchronization are not verified.'}
