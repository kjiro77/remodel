"""Synthetic fixtures only. Run from the repository root."""
import os
from playwright.sync_api import sync_playwright
from pathlib import Path
import json
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'))
 t=b.new_page(offline=True);t.set_default_timeout(3000);t.on('pageerror',lambda e:print(e))
 t.goto(Path('remodel.html').resolve().as_uri());t.click('#demo');print(t.inner_text('#info'));assert t.locator('tbody tr').count()==6
 def pick(k,s):t.set_input_files('#'+k,dict(name='test.'+('json' if k=='m' else 'csv'),mimeType='text/plain',buffer=s))
 pick('m',b'svdata='+json.dumps(dict(api_data=dict(api_mst_ship=[dict(api_id=1,api_name='A',api_aftershipid='2',api_afterlv=40),dict(api_id=2,api_name='B')],api_mst_shipupgrade=[]))).encode())
 for enc in ['cp932','utf-8-sig','utf-16']:
  pick('f','固有ID,艦種,艦名,艦船ID,Lv,Exp\r\n11,1,A,1,41,0'.encode(enc));t.wait_for_selector('tbody tr');print(enc,t.inner_text('tbody'));assert 'Lv達成' in t.inner_text('tbody')
 pick('f','固有ID,艦種,艦名,Lv'.encode());t.wait_for_selector('text=七四式の「データ用」CSVを選んでください');assert not t.locator('tbody tr').count()
 b.close()
