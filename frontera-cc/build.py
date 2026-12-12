import base64,sys
s=open('src.html').read()
b=base64.b64encode(open('/tmp/claude-0/s/576294167499/scratchpad/img0.png','rb').read()).decode()
open('index.html','w').write(s.replace('__LOGO__',b))
print('ok',len(s)+len(b))
