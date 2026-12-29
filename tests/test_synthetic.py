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
 # Public sample shape, synthetic values only.
 csv='固有ID,艦種,艦名,艦船ID,Lv\n123,1,架空艦,1,10\n124,1,別艦,2,20'.encode()
 ships=[dict(api_id='1',api_aftershipid=' 2 ',api_afterlv='30'),dict(api_id=2,api_aftershipid='0',api_afterlv=0),dict(api_id=3)]
 upgrades=[dict(api_current_ship_id=0,api_id=i+4,api_upgrade_level=0) for i in range(109)]
 upgrades.append(dict(api_current_ship_id=' 1 ',api_id='3',api_upgrade_level='40'))
 def master():
  pick('m',b'svdata='+json.dumps(dict(api_data=dict(api_mst_ship=ships,api_mst_shipupgrade=upgrades))).encode())
  t.wait_for_function("document.querySelector('#info').innerText.includes('入力 2 隻')")
 pick('f',csv)
 master()
 assert '109 行' in t.inner_text('#info') and '暫定' not in t.inner_text('#info')
 assert t.locator('tbody tr').count()==2 and '別候補' in t.inner_text('tbody')
 assert t.locator('tbody tr td:nth-child(6)').all_inner_texts()==['30','40']
 for x in ['0',None,'', '  ']:
  upgrades.append(dict(api_current_ship_id=x,api_id=3,api_upgrade_level='0'))
 upgrades.append(dict(api_id=3))
 master()
 assert '114 行' in t.inner_text('#info')
 for x in [0,'SECRET',-1,True,[1],{}]:
  upgrades.append(dict(api_current_ship_id=x,api_id=3,api_upgrade_level=55))
 upgrades.append(dict(api_current_ship_id=2,api_id=None,api_upgrade_level=55))
 ships.append(dict(api_id=4,api_aftershipid='SECRET'))
 master()
 diag=t.inner_text('#diag')
 assert '暫定' in t.inner_text('#info') and '要確認' in t.inner_text('tbody')
 assert all(x not in diag for x in ['SECRET','架空艦','123'])
 assert 'api_mst_ship.api_aftershipid' in diag and 'api_mst_shipupgrade.api_id' in diag
 print('v1.1.0 regression OK')
 b.close()
