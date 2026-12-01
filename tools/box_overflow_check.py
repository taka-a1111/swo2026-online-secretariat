# -*- coding: utf-8 -*-
"""枠（罫線・背景のある箱）から文字がはみ出していないかを、幅ごとに測る。
使い方: python3 box_overflow_check.py <URL> [幅,幅,...]
ページ全体の横スクロール（scrollWidth）では見つからない「枠の中のはみ出し」を拾う。"""
import sys, asyncio
from playwright.async_api import async_playwright
URL = sys.argv[1]
WIDTHS = [int(x) for x in (sys.argv[2] if len(sys.argv) > 2 else '320,375,414,768,900,1024,1280,1440').split(',')]
JS = r'''()=>{
 const out=[];
 const boxes=[...document.querySelectorAll('body *')].filter(el=>{
   const cs=getComputedStyle(el); if(cs.display==='inline'||cs.display==='none') return false;
   const bw=parseFloat(cs.borderLeftWidth)+parseFloat(cs.borderRightWidth);
   const bg=cs.backgroundColor!=='rgba(0, 0, 0, 0)'&&cs.backgroundColor!=='transparent';
   return bw>0||bg;});
 const texts=[...document.querySelectorAll('body *')].filter(el=>[...el.childNodes].some(n=>n.nodeType===3&&n.textContent.trim()));
 for(const t of texts){
   const range=document.createRange(); range.selectNodeContents(t);
   const r=range.getBoundingClientRect(); if(!r.width) continue;
   let a=t.parentElement;
   while(a&&!boxes.includes(a)) a=a.parentElement;
   if(!a) continue;
   const ar=a.getBoundingClientRect(), cs=getComputedStyle(a);
   const inL=ar.left+parseFloat(cs.borderLeftWidth), inR=ar.right-parseFloat(cs.borderRightWidth);
   const over=Math.max(r.right-inR, inL-r.left);
   if(over>1) out.push([Math.round(over), t.tagName+'.'+(t.className||''), t.textContent.trim().slice(0,30), a.tagName+'.'+(a.className||'')]);
 }
 return out;}'''
async def main():
    bad = 0
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for w in WIDTHS:
            pg = await b.new_page(viewport={'width': w, 'height': 900})
            await pg.goto(URL); await pg.wait_for_timeout(700)
            res = await pg.evaluate(JS)
            sw = await pg.evaluate('document.documentElement.scrollWidth-document.documentElement.clientWidth')
            if res or sw: bad += 1
            print(w, '横スクロール', sw, 'はみ出し', res[:8])
        await b.close()
    print('NG' if bad else 'OK')
asyncio.run(main())
