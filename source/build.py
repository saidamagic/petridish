import json
s=open('src.html').read()
spr=json.load(open('assets/sprites.json'))
out=s.replace('/*SPRITES*/', json.dumps(spr).replace('<','\\u003c'))
open('../index.html','w').write(out)
print('index.html', round(len(out)/1024),'KB', 'lines', out.count('\n'))
