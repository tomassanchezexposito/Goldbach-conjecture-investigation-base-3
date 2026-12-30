from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
    page=browser.new_page(); errors=[];page.on('pageerror',lambda e: errors.append(str(e)))
    page.set_content(Path('Sanchez_v3_RC.html').read_text())
    def run(data):
        page.locator('#numbers').fill(data);page.locator('#run').click();page.wait_for_function("document.querySelector('#run').disabled === false",timeout=30000);return page.locator('#out').inner_text(),page.locator('#status').inner_text()
    out,st=run('4\n45\n49\n97\n18446744030759878681');assert st=='Completed.',(out,st)
    assert '4,1,2,2,' in out and '45,3,0,0,' in out and '49,1,7,7,' in out and '97,2,0,0,' in out and '18446744030759878681,1,4294967291,4294967291,' in out
    page.locator('#useList').check();page.locator('#file').set_input_files({'name':'test.txt','mimeType':'text/plain','buffer':b'3\n5\n7\n'});out,st=run('15\n9\n22\n49');assert st=='Completed.' and '15,1,3,5,' in out and '9,1,3,3,' in out and '22,5,0,0,' in out and '49,1,7,7,' in out
    page.locator('#file').set_input_files({'name':'bad.txt','mimeType':'text/plain','buffer':b'3 9'});out,st=run('15');assert 'distinct primes' in st
    page.locator('#useList').uncheck();out,st=run('18446744073709551616');assert 'exceeds uint64' in st
    page.locator('#numbers').fill(('18446743979220271189\n')*1000);page.locator('#run').click();page.locator('#cancel').click();assert 'Cancelled' in page.locator('#status').inner_text();assert not page.locator('#run').is_disabled()
    out,st=run('21');assert st=='Completed.' and '21,1,3,7,' in out
    with page.expect_download() as dl:page.locator('#save').click()
    assert dl.value.suggested_filename=='sanchez_v3_rc.csv'
    assert not errors,errors
    print('Chromium functional scenarios: 7 passed; page errors: 0')
    browser.close()
