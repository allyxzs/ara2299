from pathlib import Path
from playwright.sync_api import sync_playwright
def check(browser,folder,shots=False):
 p=browser.new_page(viewport=dict(width=320,height=740))
 errors=[]
 p.on('pageerror',lambda err:errors.append(str(err)))
 p.goto((folder/'index.html').resolve().as_uri())
 for i,lang in enumerate(['en','pt-BR','es']):
  p.select_option('select',index=i)
  p.reload()
  assert p.locator('html').get_attribute('lang')==lang
  assert p.locator('h1').inner_text()
  assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
  if p.locator('a').count():
   assert p.locator('a').count()==99
   p.fill('input','Piano')
   assert p.locator('a').count()==5
  elif p.locator('textarea').count():
   p.fill('textarea','♪')
   p.reload()
   assert p.input_value('textarea')=='♪'
   p.fill('textarea','')
  else:
   before=p.inner_text('article')
   p.locator('button').last.click()
   if p.locator('input').count():p.locator('button').first.click()
   assert before!=p.inner_text('article')
 if shots:
  p.set_viewport_size(dict(width=800,height=630))
  for i in range(3):
   p.select_option('select',index=i)
   p.screenshot(path=str(folder/f'{i}.png'))
 assert not errors,errors
 p.close()
if __name__=='__main__':
 with sync_playwright() as pw:
  with pw.chromium.launch() as browser:check(browser,Path.cwd(),True)
 from PIL import Image
 imgs=[Image.open(f'{i}.png').convert('RGB') for i in range(3)]
 imgs[0].save('screen.png')
 imgs[0].save('tour.gif',save_all=True,append_images=imgs[1:],duration=1500,loop=0)
