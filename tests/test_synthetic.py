"""Synthetic fixtures only. Run from the repository root."""
import os
from playwright.sync_api import sync_playwright
from pathlib import Path
import json
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'))
 t=b.new_page(offline=True);t.set_default_timeout(3000);t.on('pageerror',lambda e:print(e))
 t.goto(Path('remodel.html').resolve().as_uri());t.click('#demo');print(t.inner_text('#info'));assert t.locator('tbody tr').count()==4
 def pick(k,s):t.set_input_files('#'+k,dict(name='test.'+('json' if k=='m' else 'csv'),mimeType='text/plain',buffer=s))
 pick('m',b'svdata='+json.dumps(dict(api_data=dict(api_mst_ship=[dict(api_id=1,api_name='A',api_aftershipid='2',api_afterlv=40),dict(api_id=2,api_name='B')],api_mst_shipupgrade=[]))).encode())
 for enc in ['cp932','utf-8-sig','utf-16']:
  pick('f','固有ID,艦種,艦名,艦船ID,Lv,Exp\r\n11,1,A,1,41,0'.encode(enc));t.wait_for_selector('tbody tr');print(enc,t.inner_text('tbody'));assert 'Lv達成' in t.inner_text('tbody')
 pick('f','固有ID,艦種,艦名,Lv'.encode());t.wait_for_selector('text=七四式の「データ用」CSVを選んでください');assert not t.locator('tbody tr').count()
 # Upgrade stages must never be used as required levels or extra paths.
 csv='固有ID,艦種,艦名,艦船ID,Lv\n123,1,架空艦,1,10\n124,1,別艦,3,20'.encode()
 ships=[dict(api_id='1',api_aftershipid=' 2 ',api_afterlv='20'),dict(api_id=2,api_aftershipid=3,api_afterlv=70),dict(api_id=3)]
 upgrades=[dict(api_current_ship_id=0,api_id=4,api_upgrade_level=0),
           dict(api_current_ship_id=1,api_id=2,api_upgrade_level=1),
           dict(api_current_ship_id=2,api_id=3,api_upgrade_level=2),
           dict(api_current_ship_id=1,api_id=4,api_upgrade_level=3)]
 def master(**extra):
  pick('m',b'svdata='+json.dumps(dict(api_data=dict(api_mst_ship=ships,**extra))).encode())
  t.wait_for_function("document.querySelector('#info').innerText.includes('入力 2 隻')")
 pick('f',csv)
 master(api_mst_shipupgrade=upgrades)
 assert t.locator('tbody tr').count()==1 and '暫定' not in t.inner_text('#info')
 assert t.locator('tbody td').all_inner_texts()[4:7]==['70','70','60']
 assert '20 →' in t.inner_text('tbody')
 ships[0]['api_afterlv']=0
 master(api_mst_shipupgrade=upgrades)
 assert t.locator('tbody td').all_inner_texts()[4:8]==['70','?','?','要確認']
 assert 'api_mst_ship.api_afterlv' in t.inner_text('#diag')
 ships.append(dict(api_id=4,api_aftershipid='SECRET'))
 master()
 diag=t.inner_text('#diag')
 assert 'api_mst_ship.api_aftershipid' in diag and '暫定' in t.inner_text('#info')
 assert all(x not in diag for x in ['SECRET','架空艦','123'])
 ships[0]['api_afterlv']=20
 ships.pop()
 master()
 assert t.locator('tbody td').all_inner_texts()[4:7]==['70','70','60']
 print('api_afterlv regression OK')
 pick('f','固有ID,艦種,艦名,艦船ID,Lv\n2,1,甲,1,1\n3,1,乙,2,1'.encode())
 t.wait_for_function("document.querySelector('#info').innerText.includes('現在Lv1 2 隻')")
 assert '未到達・要確認 0 隻' in t.inner_text('#info') and not t.locator('tbody tr').count()
 pick('f','固有ID,艦種,艦名,艦船ID,Lv\n2,1,甲,1,1\n3,1,甲改,1,2\n10,1,乙,1,10'.encode())
 t.wait_for_function("document.querySelector('#info').innerText.includes('入力 3 隻')")
 assert '未到達・要確認 2 隻' in t.inner_text('#info')
 def levels():return t.locator('tbody td:nth-child(3)').all_inner_texts()
 assert levels()==['2','10']
 t.click('th:nth-child(3) button')
 assert levels()==['2','10']
 t.click('th:nth-child(3) button')
 assert levels()==['10','2']
 t.fill('#search','甲')
 assert levels()==['2'] and '1 隻' in t.inner_text('#matches')
 t.fill('#search','該当なし')
 assert not levels()
 t.fill('#search','')
 assert levels()==['10','2']
 t.click('th:first-child button')
 assert levels()==['2','10']
 print('Lv1 exclusion, search and sort OK')
 b.close()
