#!/usr/bin/env python3
"""lines.json + cleaned narration durations + the shot list below → film.json (scenes, voice starts, subtitles, credits) and audio/cues.json.
Works Town Ep. 3, Ford Geelong: cold open (the last engines → the placard's words → the route to Broadmeadows); the Works Town title
("This is Works Town." starts 1.2 s into the clip, as the tag lands); then each chapter opens on the countdown flipping down and a time card
punched with the year. A countdown chip carries the chapter's days through its scenes.
Shot values: a dict (one scene for the line), or cont(...) to keep the previous scene and add items. 'at': seconds after the line starts, or a negative fraction of it."""
import json, os, copy
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = json.load(open(os.path.join(D, 'audio/lines.json'), encoding='utf-8'))
DUR = json.load(open(os.path.join(D, 'audio/vo/dur.json')))
GAP, QGAP, TITLE, END, TAG_IN = 0.55, 1.3, 8.0, 16.0, 1.2
PRE_CARD, CARD_LEAD = 0.5, 1.6
QUIET = {'h05', 'h06', 'b04', 'w07', 'l09', 'n04', 'a10', 'e06', 'c08', 'f05', 'f08', 'm06', 'z02', 'z03'}
PAUSE = {'h04': 1.2, 'f05': 1.0}

def I(k, **o): return dict(k=k, **o)
def cont(**k): return dict(cont=True, **k)
def ST(text, at=.3, x=1540, y=200, s=64, **k): return I('stamp', text=text, x=x, y=y, s=s, at=at, **k)
def CT(to, label, at=-.5, x=1440, y=880, s=110, **k): return I('count', to=to, label=label, x=x, y=y, s=s, at=at, **k)
def pr(img, tag, cap, **k): return dict(type='print', img=img, tag=tag, cap=cap, **k)
def hero(img, tag, cap=None, **k): return dict(type='hero', img=img, tag=tag, cap=cap, box=FULL, **k)
def pair(Lp, Rp, tag, **k): return dict(type='pair', L=Lp, R=Rp, tag=tag, **k)
def typ(lines, **k): return dict(type='type', lines=lines, **k)
FULL = [0, 0, 1920, 1080]
SLV = lambda who, acc: f'{who} · STATE LIBRARY VICTORIA {acc} (OUT OF COPYRIGHT)'
AS, WS = 'AIRSPY', 'WOLFGANG SIEVERS'
NAA = lambda ctl, who='COMMONWEALTH PHOTOGRAPHER': f'{who} · NAA: {ctl} (PUBLIC DOMAIN)'
T = {  # source tags
 's_ie1066309': SLV(AS, 'H91.160/739'), 's_ie1048304': SLV(AS, 'H91.160/568'), 's_ie1046853': SLV(AS, 'H91.160/1415'), 's_ie1060551': SLV(AS, 'H91.160/1415'),
 's_ie1047425': SLV(AS, 'H91.160/1415'), 's_ie46221': SLV('PHOTOGRAPHER UNKNOWN', 'H92.374/16'), 's_ie1059955': SLV(AS, 'H91.160/1440'), 's_ie1066191': SLV(AS, 'H91.160/1149'),
 's_ie1069988': SLV(AS, 'H91.160/1149'), 's_ie1067077': SLV(AS, 'H91.160/1436'), 's_ie1067915': SLV(AS, 'H91.160/1439'), 's_ie1027014': SLV(AS, 'H91.160/1052'),
 's_ie1891983': SLV('ROBERT POCKLEY', 'H2007.25/22'), 's_ie1891824': SLV('PHOTOGRAPHER UNKNOWN', 'H2009.155/18'), 's_ie1068143': SLV(AS, 'H91.160/1415'),
 's_ie1051018': SLV(AS, 'H91.160/1415'), 's_ie1051932': SLV(AS, 'H91.160/1554'), 's_ie1025552': SLV(AS, 'H91.160/1436'),
 's_ie5696247': SLV(WS, 'H98.30/1'), 's_ie5636800': SLV(WS, 'H98.30/2'), 's_ie5695752': SLV(WS, 'H98.30/4'), 's_ie5652517': SLV(WS, 'H98.30/5'), 's_ie5637712': SLV(WS, 'H98.30/6'),
 's_ie5663648': SLV(WS, 'H98.30/7'), 's_ie1901762': SLV(WS, 'H98.30/8'), 's_ie5748759': SLV(WS, 'H98.30/9'), 's_ie5756533': SLV(WS, 'H98.30/11'), 's_ie5695769': SLV(WS, 'H98.30/12'),
 's_ie5600077': SLV(WS, 'H98.30/13'), 's_ie5669466': SLV(WS, 'H98.30/14'), 's_ie5695597': SLV(WS, 'H98.30/15'), 's_ie5764247': SLV(WS, 'H98.30/17'), 's_ie5667703': SLV(WS, 'H98.30/18'),
 's_ie5644805': SLV(WS, 'H98.30/19'), 's_ie5659369': SLV(WS, 'H98.30/20'), 's_ie5643013': SLV(WS, 'H98.30/21'), 's_ie5674898': SLV(WS, 'H98.30/21'), 's_ie1872020': SLV(WS, 'H98.30/22'),
 's_ie5707259': SLV(WS, 'H98.30/23'),
 'n7478993': NAA('A12111, 1/1955/16/12A'), 'n7495069': NAA('A12111, 1/1956/16/1'), 'n7495070': NAA('A12111, 1/1956/16/2'), 'n7495071': NAA('A12111, 1/1956/16/3'),
 'n7495072': NAA('A12111, 1/1956/16/4'), 'n8275107': NAA('A12111, 1/1959/16/41', 'DON EDWARDS'),
 'c_ute34': 'PHOTO: GTHO (PUBLIC DOMAIN)', 'c_nor25': 'CHARLES DANIEL PRATT (AIRSPY) · WIKIMEDIA COMMONS (PUBLIC DOMAIN)', 'c_const': 'STATE LIBRARY VICTORIA · WIKIMEDIA COMMONS (PUBLIC DOMAIN)',
 'c_corio27': 'WIKIMEDIA COMMONS (PUBLIC DOMAIN)', 'c_corio11': 'PHOTO: KWAH-LEBAIRE (CC BY-SA 3.0)', 'c_geepano': 'PHOTO: MARCUS WONG (CC BY-SA 3.0)',
 'c_youyang': 'PHOTO: REXNESS (CC BY-SA 2.0)', 'c_yypano': 'PHOTO: WANDERINGCHINA (CC BY-SA 3.0)', 'c_barra': 'PHOTO: ZZRBIKER (CC BY-SA 4.0)', 'c_barra195': 'PHOTO: TOM REYNOLDS (CC BY 2.0)',
 'c_xr6': 'PHOTO: EUROVISIONNIM (CC BY-SA 4.0)', 'c_xr6b': 'PHOTO: EUROVISIONNIM (CC BY-SA 4.0)', 'c_modelt': 'PHOTO: SICNAG (CC BY 2.0)', 'c_alcoa': 'PHOTO: JMCHUGH (CC BY-SA 3.0)',
 'c_stamp': 'PHOTO: MARCUS WONG (CC BY-SA 3.0)', 'c_norst': 'PHOTO: TOMMAHAWK (PUBLIC DOMAIN)', 'c_norhs': 'PHOTO: TOMMAHAWK (PUBLIC DOMAIN)', 'c_norbk': 'PHOTO: TOMMAHAWK (PUBLIC DOMAIN)',
}
P = lambda img, cap, **k: pr(img, T[img], cap, **k)
H = lambda img, cap=None, **k: hero(img, T[img], cap, **k)
side = lambda img, cap, **k: dict(img=img, cap=cap, **k)
# chapter → (days, label under the flaps, 2016 date, year, title, rail index)
CH = {'wad': (None, 'BEFORE', '', 'BEFORE', 'Wadawurrung Country', 0), 'd11': (11, 'DAYS LEFT', '26 SEPTEMBER 2016', '1925', 'The wool store', 1),
      'd10': (10, 'DAYS LEFT', '27 SEPTEMBER 2016', '1932', 'The letter', 2), 'd8': (8, 'DAYS LEFT', '29 SEPTEMBER 2016', '1943', 'Norman Lane', 3),
      'd7': (7, 'DAYS LEFT', '30 SEPTEMBER 2016', '1947', 'Across the road', 4), 'd5': (5, 'DAYS LEFT', '2 OCTOBER 2016', '1959', 'The heart stays', 5),
      'd3': (3, 'DAYS LEFT', '4 OCTOBER 2016', '2013', 'Why it closed', 6), 'd0': (0, 'LAST DAY', '7 OCTOBER 2016', '2016', 'The screen', 7),
      'now': (None, 'NOW', '', 'NOW', "What's left", 8)}
CHIP = {'d11': ('11', 'DAYS LEFT', '26 SEP 2016'), 'd10': ('10', 'DAYS LEFT', '27 SEP 2016'), 'd8': ('8', 'DAYS LEFT', '29 SEP 2016'), 'd7': ('7', 'DAYS LEFT', '30 SEP 2016'),
        'd5': ('5', 'DAYS LEFT', '2 OCT 2016'), 'd3': ('3', 'DAYS LEFT', '4 OCT 2016'), 'd0': ('0', 'LAST DAY', '7 OCT 2016'), 'now': ('', 'AFTER · 2016 →', '')}
WALL = lambda photos, tag, **k: dict(type='wall', tag=tag, photos=photos, cam=[[0, 960, 540, 1.0, 0], [12, 970, 525, 1.05, 0]], **k)
ph = lambda img, x, y, w, h, r, at, cap, **k: dict(img=img, x=x, y=y, w=w, h=h, r=r, at=at, cap=cap, **k)
S = {
 # ── cold open ──
 'h01': H('s_ie5695597', 'Engine assembly, Ford Geelong · 1951', z=[1.0, 1.1], grade='b'),
 'h03': H('s_ie5695769', 'Engine blocks, Ford Geelong · 1951', z=[1.04, 1.14], grade='b'),
 'h04': dict(type='map', mode='route', on=.25, bLab='BROADMEADOWS · THE LAST CAR', dist='AN HOUR UP THE ROAD', items=[ST('7 OCTOBER 2016', at=-.5, x=1500, y=150, s=50)]),
 'h05': H('s_ie1059955', 'The Ford plant, Norlane, Geelong · 1926', z=[1.0, 1.1], grade='b', items=[ST('1925 – 2016', at=-.25, x=1540, y=170, s=60)]),
 'h06': WALL([ph('c_ute34', 330, 470, 460, 340, -2, .1, 'THE UTE SHE ASKED FOR · 1934 MODEL', grade='m'), ph('s_ie5663648', 810, 490, 400, 360, 1.5, -.18, 'DESIGN, FORD GEELONG · 1951'),
        ph('n7495072', 1250, 470, 420, 330, -1, -.32, 'MIGRANT WORKERS · 1956'), ph('s_ie5643013', 1650, 490, 400, 330, 1, -.55, 'THE ENGINE LINE · 1951')],
        'GTHO (PD) · STATE LIBRARY VICTORIA: W. SIEVERS (OUT OF COPYRIGHT) · NAA: A12111, 1/1956/16/4 (PD)'),
 'h06b': H('s_ie1027014', 'Ford, Melbourne Road, North Geelong · 1938', z=[1.0, 1.08], grade='b'),
 # ── before ──
 'b02': dict(type='map', mode='bay', wad=-.25, yy=99, z1=1.06),
 'b03': H('c_yypano', 'The You Yangs · photo 2016', z=[1.0, 1.08], grade='m', fy=.6),
 'b04': P('c_corio27', 'Corio Bay and North Geelong · 1927'),
 # ── 11 days left · 1925 ──
 'w02': H('s_ie1048304', 'North Geelong and Corio Bay · 1926', z=[1.0, 1.08], items=[ST('31 MARCH 1925', at=.4, x=1520, y=170, s=56)]),
 'w03': H('s_ie1891824', 'Ford Works, Geelong · 1925', z=[1.02, 1.1]),
 'w04': H('c_modelt', 'A 1925 Model T · photo 2015', z=[1.0, 1.08], grade='s', items=[ST('1 JULY 1925', at=.4, x=1500, y=170, s=56), ST('ABOUT £185', at=-.5, x=1500, y=290, s=48, seed=2)]),
 'w05': H('s_ie1066309', 'Looking from Norlane towards Geelong · 1 October 1925', z=[1.0, 1.1]),
 'w06': pair(side('s_ie1046853', 'Building the plant · 1925'), side('s_ie1059955', 'Finished · 1926', at=-.4), SLV(AS, 'H91.160/1415, /1440')),
 'w07': H('s_ie1066191', 'The plant, Norlane · March 1926', z=[1.04, 1.14]),
 # ── 10 days left · 1932 ──
 'l02': dict(type='letter'), 'l03': cont(), 'l04': cont(), 'l05': cont(),
 'l06': H('c_ute34', 'A 1934 Ford coupe utility, National Motor Museum, Birdwood · photo 2010', z=[1.0, 1.08], grade='m'),
 'l08': P('s_ie5663648', 'Design and body work, Ford Geelong · 1951', items=[ST('46 YEARS AT FORD', at=.6, x=1540, y=180, s=50)]),
 'l09': H('s_ie1067077', 'The Ford plant, Geelong · February 1934', z=[1.0, 1.08]),
 # ── 8 days left · 1943 ──
 'n02': H('s_ie1051932', 'The Ford plant, North Geelong · March 1936', z=[1.0, 1.08]),
 'n03': typ(['NORMAN LANE', 'SINGAPORE · 1942', 'BURMA–THAILAND RAILWAY · 1943'], s=84, step=1.3, hl=0, img='s_ie1066309', at=.2),
 'n04': H('c_nor25', 'The land north of the plant, Norlane · October 1925', z=[1.02, 1.1], items=[ST('NOR · LANE', at=-.5, x=1500, y=180, s=64)]),
 # ── 7 days left · 1947 ──
 'a02': typ(['30 SEPTEMBER 2016', 'NO GEELONG WORKER', 'AT THE BIG FAREWELL'], s=78, step=.9, hl=0, img='s_ie5696247', at=.1,
            items=[I('txt', text='AS REPORTED BY THE GEELONG ADVERTISER', x=960, y=860, s=22, f='Mono', al='center', at=1.6)]),
 'a03': H('s_ie1891983', 'The Ford and International Harvester plants, with the new houses · 1953', z=[1.0, 1.1]),
 'a04': dict(type='houses', hs=.3), 'a05': cont(),
 'a06': dict(type='clock'),
 'a08': P('n8275107', 'Branko Kacavenda, machinist, Ford Geelong · 1959'),
 'a09': WALL([ph('n7495069', 420, 470, 520, 410, -2, .1, 'FORD GEELONG · 1956'), ph('n7495071', 980, 490, 520, 410, 1.5, -.3, 'FORD GEELONG · 1956'),
        ph('n7495072', 1530, 470, 500, 390, -1, -.55, 'FORD GEELONG · 1956')], NAA('A12111, 1/1956/16/1–4')),
 'a10': H('c_norst', 'A Norlane street · photo 2010', z=[1.0, 1.08], grade='m'),
 # ── 5 days left · 1959 ──
 'e02': dict(type='map', mode='route', on=-.55, bLab='BROADMEADOWS · 1959', dist='ABOUT AN HOUR BY ROAD'),
 'e03': dict(type='heart', split=.3), 'e04': cont(), 'e05': cont(),
 'e06': H('c_barra', 'A Barra straight six in a Falcon ute · photo 2024', z=[1.0, 1.08], grade='m'),
 # ── 3 days left · 2013 ──
 'c02': typ(['23 MAY 2013', 'FORD AUSTRALIA WILL STOP', 'BUILDING CARS AND ENGINES'], s=76, step=1.0, hl=0, img='s_ie1027014', at=.1),
 'c03': H('c_stamp', 'Ford\'s Geelong stamping plant, Norlane · 2009', z=[1.0, 1.08], grade='m',
          items=[CT(510, 'JOBS · GEELONG', at=.2, x=560, y=870, s=120), CT(650, 'JOBS · BROADMEADOWS', at=.3, x=1360, y=870, s=120, dur=1.6)]),
 'c05': dict(type='cost'),
 'c06': H('s_ie5696247', 'New Fords waiting outside the plant, Geelong · 1951', z=[1.0, 1.08]),
 'c07': dict(type='cost', mode='ends', r2=-.45, r3=-.6),
 'c08': P('s_ie5644805', 'At work, Ford Geelong · 1951', items=[ST('3 YEARS\' NOTICE', at=.3, x=1520, y=180, s=54)]),
 # ── last day ──
 'f02': P('n7495072', 'Workers leaving the Ford plant, Geelong · 1956', items=[CT(300, 'LEFT AT GEELONG, SEPTEMBER 2016', at=.3, x=1540, y=880, s=120, **{'from': 510})]),
 'f03': H('s_ie5695769', 'Engine blocks, Ford Geelong · 1951', z=[1.04, 1.12], grade='b', items=[ST('26 SEPTEMBER 2016', at=.3, x=1500, y=170, s=54), ST('THE LAST TWO ENGINES', at=-.5, x=1500, y=280, s=40, seed=2)]),
 'f04': dict(type='screen', img='c_xr6b', tag=T['c_xr6b'] + ' · A 2016 FALCON XR6, NOT THE LAST CAR ITSELF', fy=.6, heads=-.5),
 'f05': cont(),
 'f06': P('s_ie5764247', 'The machine shop, Ford Geelong · 1951', items=[CT(600, 'JOBS ENDED, 7 OCTOBER 2016', at=.2, x=1540, y=880, s=110, pre='ABOUT ')]),
 'f08': H('s_ie1069988', 'The Ford plant, Norlane · March 1926', z=[1.0, 1.1], items=[ST('1925 → 2016', at=.3, x=1540, y=170, s=60)]),
 # ── now ──
 'm02': dict(type='sign', img='c_stamp', tag=T['c_stamp'], steps=[dict(v='FORD', y='1925–2016', at=.05, sub='FORD MOTOR COMPANY OF AUSTRALIA'), dict(v='FORTEK', y='2019', at=-.3, sub='PELLIGRA GROUP BUYS THE SITE')]),
 'm03': cont(), 'm04': cont(),
 'm05': H('c_alcoa', 'Point Henry aluminium smelter, across the bay · 2013', z=[1.0, 1.08], grade='m', items=[ST('CLOSED 2014', at=-.45, x=1520, y=170, s=56)]),
 'm06': H('c_norhs', 'A house in Norlane · photo 2010', z=[1.0, 1.08], grade='m', items=[ST('WADAWURRUNG COUNTRY', at=-.55, x=1360, y=180, s=56)]),
 # ── close ──
 'z01': dict(type='letter'),
 'z02': H('c_ute34', 'A 1934 Ford coupe utility · photo 2010', z=[1.04, 1.14], grade='m'),
 'z03': WALL([ph('s_ie1872020', 330, 470, 440, 360, -2, .1, 'FORD GEELONG · 1951'), ph('s_ie5659369', 790, 490, 420, 340, 1.5, -.2, 'FORD GEELONG · 1951'),
        ph('n7495071', 1230, 470, 420, 330, -1, -.35, 'FORD GEELONG · 1956'), ph('s_ie5707259', 1650, 490, 400, 320, 1, -.5, 'FORD GEELONG · 1951')],
        'STATE LIBRARY VICTORIA: W. SIEVERS (OUT OF COPYRIGHT) · NAA: A12111, 1/1956/16/3 (PD)'),
 'z04': H('s_ie1067915', 'The Ford plant, Geelong · September 1927', z=[1.0, 1.08]),
}
# sign steps added by later lines (relative to their own lines)
SIGN = {'m03': dict(v='FORD DESIGN', y='STILL HERE', sub='RESEARCH, DESIGN AND ENGINEERING'), 'm04': dict(v='VACCINATION', y='2021', sub='GEELONG\'S MASS VACCINATION CENTRE')}
# ── timeline ──
scenes, subs, voice, cues = [], [], [], []
def add(sc, t0): sc = dict(sc); sc['t0'] = round(t0, 3); scenes.append(sc); return sc
def rel(v, vt, t0, d): return round(vt - t0 + (v if v >= 0 else -v * d), 3)
t = 0.4; prev_ch = None; title_t = None; prev_days = None
CARDS = {l['id']: l.get('card') for l in L}
for l in L:
    lid, ch = l['id'], l['chapter']
    if CARDS.get(lid):   # a silent quote card
        c = CARDS[lid]
        if c.get('kind') == 'placard': add(dict(type='placard', q=c['q'], src=c['src'], img='s_ie5643013', vd=c['hold']), t)
        else: add(dict(type='card', q=c['q'], who=c['who'], role=c['role'], src=c['src'], img={'l07': 'c_ute34', 'a07': 'n7478993', 'c04': 'c_stamp', 'f07': 's_ie5652517'}.get(lid, 's_ie5696247')), t)
        cues.append(dict(k='paper', t=round(t, 3))); t += c['hold'] + .9; prev_ch = ch; continue
    d = DUR[lid]
    if ch != prev_ch and ch in CH:   # the chapter's countdown card carries its first line
        t += PRE_CARD; days, lab, date, yr, title, idx = CH[ch]
        add(dict(type='tag', days=days, prevDays=prev_days, label=lab, date=date, year=yr, title=title, idx=idx, line=lid), t)
        cues.append(dict(k='flap', t=round(t + .35, 3))); cues.append(dict(k='punch', t=round(t + 1.05, 3)))
        if days is not None: prev_days = days
        vt = t + CARD_LEAD; voice.append(dict(id=lid, t=round(vt, 3), d=d)); subs.append(dict(t0=round(vt, 3), t1=round(vt + d, 3), text=' · '.join(l['subs'])))
        t = max(vt + d + .9, t + 4.2); prev_ch = ch; continue
    new_ch = ch != prev_ch; prev_ch = ch; vt = t
    if lid == 'h07':   # "This is Works Town." — the title clip starts TAG_IN s before the line, so the words land as the tag catches
        t0 = round((vt + .2) * 30) / 30; title_t = t0; vt = t0 + TAG_IN; add(dict(type='title'), t0)
        voice.append(dict(id=lid, t=round(vt, 3), d=d)); cues.append(dict(k='title', t=t0)); t = t0 + TITLE + .3; continue
    sh = S.get(lid)
    if sh is None: raise SystemExit(f'no shot for {lid}')
    if sh.get('cont'):
        last = scenes[-1]
        for it in sh.get('items', []): it = dict(it); it['at'] = rel(it.get('at', .4), vt, last['t0'], d); last.setdefault('items', []).append(it)
        rt = round(vt - last['t0'], 3)
        if lid == 'l05': last['bp'] = rt
        if lid == 'a05': last['fam'] = rt + .3
        if lid == 'e04': last['v8'] = rt + d * .55
        if lid == 'e05': last['barra'] = rt + .4
        if lid == 'f05': last['heads'] = rt + .2
        if lid in SIGN: st = dict(SIGN[lid]); st['at'] = rt + .1; last['steps'].append(st)
    else:
        sc = copy.deepcopy(sh); sc['line'] = lid; sc['vd'] = d
        if ch in CHIP: sc['chip'] = CHIP[ch][:2]; sc['chipDate'] = CHIP[ch][2]
        if any(s_['type'] == 'tag' for s_ in scenes[-1:]): sc['chipIn'] = 1
        add(sc, max(0.0, vt - .25))
    voice.append(dict(id=lid, t=round(vt, 3), d=d))
    if any(l['subs']):
        tot = sum(len(s) for s in l['subs']); a = vt
        for s in l['subs']:
            b = a + d * len(s) / tot; subs.append(dict(t0=round(a, 3), t1=round(b, 3), text=s)); a = b
    t = vt + d + (QGAP if lid in QUIET else GAP) + PAUSE.get(lid, 0)
end = add(dict(type='end', img='c_youyang', grade='m'), t + .4); DURT = round(t + .4 + END, 3)
for a, b in zip(scenes, scenes[1:] + [None]): a['t1'] = b['t0'] if b else DURT
scenes[0]['t0'] = 0.0
CREDITS = ['The Last 11 Days of Ford Australia\'s First Factory',
           'PHOTOGRAPHS · STATE LIBRARY VICTORIA: AIRSPY, WOLFGANG SIEVERS (1951), ROBERT POCKLEY (1953) AND OTHERS (OUT OF COPYRIGHT)',
           'NATIONAL ARCHIVES OF AUSTRALIA: COMMONWEALTH PHOTOGRAPHERS AND DON EDWARDS (PUBLIC DOMAIN)',
           'GTHO · MARCUS WONG · TOMMAHAWK · REXNESS · WANDERINGCHINA · ZZRBIKER · EUROVISIONNIM · SICNAG · JMCHUGH',
           '(CC BY / CC BY-SA / PUBLIC DOMAIN — FULL LIST IN THE DESCRIPTION)',
           'MAP · NATURAL EARTH (PUBLIC DOMAIN) · DRAWINGS AND DIAGRAMS: OURS, ILLUSTRATIVE',
           'SOURCES · VICTORIAN HERITAGE DATABASE · AUSTRALIAN DICTIONARY OF BIOGRAPHY · VICTORIAN PLACES',
           'FORD AUSTRALIA · GEELONG ADVERTISER · REUTERS · GOAUTO · WHICHCAR',
           'WE ACKNOWLEDGE THE WADAWURRUNG PEOPLE, TRADITIONAL OWNERS OF THE COUNTRY IN THIS FILM,',
           'AND PAY OUR RESPECTS TO THEIR ELDERS, PAST AND PRESENT.',
           'MUSIC · ORIGINAL SCORE']
film = dict(need=['s_ie5643013', 'c_stamp', 'c_xr6b'], dur=DURT, scenes=scenes, subs=subs, voice=voice, credits=CREDITS)
json.dump(film, open(os.path.join(D, 'film.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
for s in scenes:
    for it in s.get('items', []):
        if it.get('k') in ('stamp', 'count'):
            a = it.get('at', .4); cues.append(dict(k=it['k'], t=round(s['t0'] + (a if a >= 0 else -a * s.get('vd', s['t1'] - s['t0'])), 3)))
    if s['type'] in ('hero', 'print', 'pair') and not s.get('noflash'): cues.append(dict(k='shutter', t=s['t0']))
    if s['type'] == 'sign':
        for st in s['steps']: cues.append(dict(k='flap', t=round(s['t0'] + st['at'], 3)))
json.dump(dict(dur=DURT, voice=voice, cues=sorted(cues, key=lambda c: c['t']), title=title_t,
               scenes=[dict(type=s['type'], t0=s['t0'], t1=s['t1'], line=s.get('line'), chapter=s.get('chap')) for s in scenes]),
          open(os.path.join(D, 'audio/cues.json'), 'w'), indent=0)
print(f'{len(scenes)} scenes, {DURT:.1f} s = {DURT / 60:.2f} min, title at {title_t} (frame {round(title_t * 30)})')
for s in scenes:
    if s['type'] == 'tag': print(f"{int(s['t0'] // 60)}:{int(s['t0'] % 60):02d} {s['days']} · {s['year']} · {s['title']}")
