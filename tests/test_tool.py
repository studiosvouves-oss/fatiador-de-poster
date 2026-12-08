"""Teste ponta a ponta: abre a ferramenta num Chromium headless e gera PDF, ZIP e folha de teste."""
import asyncio, sys, os, zipfile, io
from playwright.async_api import async_playwright
from pypdf import PdfReader

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = 'file://' + os.path.join(ROOT, 'index.html')
OUT = os.environ.get('OUT', os.path.join(ROOT, 'tests', 'out'))
SVG = os.environ.get('SVG')

async def stats(pg):
    return await pg.evaluate("[...document.querySelectorAll('#sFinal,#sPages,#sQ')].map(e=>e.textContent).join(' | ')")

async def download(pg, sel, name):
    async with pg.expect_download(timeout=120000) as d:
        await pg.click(sel)
    path = os.path.join(OUT, name)
    await (await d.value).save_as(path)
    return path

async def main():
    os.makedirs(OUT, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width': 1280, 'height': 900}, accept_downloads=True)
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(URL)
        await pg.wait_for_timeout(800)
        # etapas visíveis
        assert await pg.locator('.step[data-s="1"]').is_visible()
        await pg.click('#next1')
        # modo por folhas, 4x3, com mapa
        await pg.click('#mSheets')
        await pg.fill('#cols', '4'); await pg.fill('#rows', '3'); await pg.evaluate("document.getElementById('orient').value='p'")
        await pg.wait_for_timeout(300)
        print('folhas:', await stats(pg))
        await pg.click('[data-go="3"]')
        assert await pg.locator('#cmp .paper').count() >= 2
        pdf = await download(pg, '#go', 'poster.pdf')
        n = len(PdfReader(pdf).pages)
        assert n == 13, f'esperava 13 páginas (mapa + 12), veio {n}'
        # verso numerado
        await pg.click('#adv summary'); await pg.check('#backNum')
        pdf2 = await download(pg, '#go', 'poster-verso.pdf')
        assert len(PdfReader(pdf2).pages) == 25
        await pg.uncheck('#backNum')
        # folha de teste
        tpdf = await download(pg, '#test', 'teste.pdf')
        assert len(PdfReader(tpdf).pages) == 1
        # ZIP
        await pg.click('#adv + details summary')
        z = await download(pg, '#zip', 'folhas.zip')
        assert len(zipfile.ZipFile(z).namelist()) == 12
        # modo tamanho + comparador
        await pg.click('[data-step="2"]'); await pg.click('#mSize'); await pg.fill('#tw', '84'); await pg.fill('#th', '89'); await pg.wait_for_timeout(300)
        print('tamanho:', await stats(pg))
        await pg.click('[data-go="3"]')
        assert await pg.locator('#cmp button').count() >= 2
        # retícula
        await pg.click('[data-for=effect] [data-val=dots]'); await pg.wait_for_timeout(300)
        pdf3 = await download(pg, '#go', 'reticula.pdf')
        assert len(PdfReader(pdf3).pages) > 1
        await pg.click('[data-for=effect] [data-val=none]')
        # faixa de texto
        await pg.click('[data-step="1"]'); await pg.click('[data-src=text]'); await pg.click('#bGo'); await pg.wait_for_timeout(1500)
        print('faixa:', await stats(pg))
        # SVG com tamanho físico
        if SVG:
            await pg.click('[data-src=file]'); await pg.set_input_files('#file', SVG); await pg.wait_for_timeout(1500)
            print('svg:', await stats(pg))
        for st in ['1','2','3','4']:
            await pg.click(f'[data-step="{st}"]'); await pg.wait_for_timeout(300)
            await pg.screenshot(path=os.path.join(OUT, f'step-{st}.png'), full_page=True)
        for v in ['crop', 'wall', 'real', 'grid']:
            await pg.click(f'[data-v={v}]'); await pg.wait_for_timeout(300)
            await pg.screenshot(path=os.path.join(OUT, f'view-{v}.png'))
        await pg.set_viewport_size({'width': 390, 'height': 800}); await pg.wait_for_timeout(300)
        assert await pg.evaluate('document.documentElement.scrollWidth') <= 392, 'página mais larga que o celular'
        print('erros:', errs)
        assert not errs, errs
        await b.close()
    print('OK')

asyncio.run(main())
