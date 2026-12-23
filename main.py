import pygame, random, json, os, math, array, socket, threading
WIDTH, HEIGHT, FPS = 1920, 1080, 60
FOV, Z_NEAR, Z_FAR = 780.0, 50.0, 2600.0
WORLD_W, SKY_TOP_Y, GROUND_Y, PLAYER_Z = 1250.0, -440.0, 260.0, 320.0
SAVE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'savegame_online.json')


CHAPTERS = [{'name': 'CH 1: SUNSET CANYON', 'boss': 'GOLIATH SIEGE TANK', 'zenith': (16, 28, 58), 'horizon': (235, 135, 75), 'sun': (255, 225, 140), 'g_near': (145, 92, 54), 'g_far': (92, 58, 42), 'grid': (185, 125, 78), 'rock': (108, 62, 42), 'shape': 'MESA'}, {'name': 'CH 2: NEON METROPOLIS', 'boss': 'CYBER DREADNOUGHT', 'zenith': (8, 10, 28), 'horizon': (90, 35, 145), 'sun': (0, 235, 255), 'g_near': (24, 30, 56), 'g_far': (14, 18, 36), 'grid': (0, 210, 240), 'rock': (28, 38, 72), 'shape': 'CITY'}, {'name': 'CH 3: ARCTIC RIDGE', 'boss': 'CRYO CRAWLER', 'zenith': (12, 36, 68), 'horizon': (155, 215, 245), 'sun': (240, 252, 255), 'g_near': (185, 215, 235), 'g_far': (120, 155, 185), 'grid': (130, 175, 210), 'rock': (115, 165, 210), 'shape': 'SPIRE'}, {'name': 'CH 4: VOLCANIC CALDERA', 'boss': 'OBSIDIAN OVERLORD', 'zenith': (32, 8, 14), 'horizon': (220, 65, 35), 'sun': (255, 175, 50), 'g_near': (52, 24, 24), 'g_far': (28, 12, 14), 'grid': (255, 95, 45), 'rock': (48, 18, 18), 'shape': 'VOLCANO'}, {'name': 'CH 5: EMERALD ARCHIPELAGO', 'boss': 'LEVIATHAN CRUISER', 'zenith': (10, 42, 65), 'horizon': (65, 195, 185), 'sun': (255, 245, 175), 'g_near': (18, 115, 145), 'g_far': (12, 72, 105), 'grid': (85, 235, 215), 'rock': (34, 118, 68), 'shape': 'MESA'}, {'name': 'CH 6: GOLDEN PYRAMIDS', 'boss': 'PHARAOH COLOSSUS', 'zenith': (24, 18, 52), 'horizon': (245, 175, 75), 'sun': (255, 235, 130), 'g_near': (195, 145, 68), 'g_far': (135, 95, 45), 'grid': (235, 185, 95), 'rock': (175, 125, 52), 'shape': 'SPIRE'}, {'name': 'CH 7: CYBER MATRIX', 'boss': 'OMEGA MAINFRAME', 'zenith': (4, 18, 12), 'horizon': (18, 125, 65), 'sun': (80, 255, 140), 'g_near': (10, 38, 24), 'g_far': (6, 20, 14), 'grid': (40, 255, 120), 'rock': (16, 65, 38), 'shape': 'CITY'}, {'name': 'CH 8: ORBITAL ASTEROIDS', 'boss': 'STARFORGE TITAN', 'zenith': (4, 4, 12), 'horizon': (35, 25, 65), 'sun': (255, 120, 220), 'g_near': (22, 20, 38), 'g_far': (10, 10, 20), 'grid': (160, 95, 255), 'rock': (58, 52, 78), 'shape': 'VOLCANO'}]

JETS = [
    {'name': 'F-16C FALCON', 'role': 'MULTIROLE INTERCEPTOR', 'cost': 0, 'spd': 13.5, 'hp': 3, 'fire': 0.16, 'mesh': 'F16', 'body': (168, 178, 190), 'wing': (138, 148, 162), 'dark': (72, 80, 92), 'trim': (0, 215, 255), 'glass': (40, 145, 195)},
    {'name': 'F-22 RAPTOR', 'role': 'STEALTH AIR SUPERIORITY', 'cost': 40, 'spd': 15.5, 'hp': 4, 'fire': 0.14, 'mesh': 'F22', 'body': (64, 70, 82), 'wing': (48, 53, 64), 'dark': (28, 32, 40), 'trim': (255, 185, 55), 'glass': (215, 165, 45)},
    {'name': 'SU-57 FELON', 'role': 'TWIN-ENGINE STRIKER', 'cost': 90, 'spd': 16.5, 'hp': 4, 'fire': 0.13, 'mesh': 'SU57', 'body': (115, 142, 168), 'wing': (82, 108, 136), 'dark': (44, 62, 84), 'trim': (70, 235, 255), 'glass': (30, 120, 175)},
    {'name': 'A-10 WARTHOG', 'role': 'ARMORED TANK BUSTER', 'cost': 140, 'spd': 12.0, 'hp': 6, 'fire': 0.11, 'mesh': 'A10', 'body': (158, 138, 102), 'wing': (122, 108, 78), 'dark': (68, 62, 46), 'trim': (255, 110, 40), 'glass': (55, 130, 115)},
    {'name': 'X-29 PROTOTYPE', 'role': 'FORWARD-SWEPT HYPERSONIC', 'cost': 200, 'spd': 18.0, 'hp': 5, 'fire': 0.10, 'mesh': 'X29', 'body': (236, 240, 246), 'wing': (205, 212, 222), 'dark': (185, 38, 52), 'trim': (255, 55, 80), 'glass': (25, 45, 85)},     {'name': 'SPITFIRE MK.IX', 'role': 'WWII ELLIPTICAL INTERCEPTOR', 'cost': 0, 'spd': 14.5, 'hp': 4, 'fire': 0.12, 'mesh': 'SPITFIRE', 'body': (92, 108, 78), 'wing': (74, 88, 62), 'dark': (58, 52, 44), 'trim': (225, 195, 45), 'glass': (145, 205, 235)}

]

def project_3d(x, y, z, cx=0.0, cy=0.0):
    z = max(12.0, z); sc = FOV / z
    return WIDTH * 0.5 + (x - cx) * sc, HEIGHT * 0.44 + (y - cy) * sc, sc

def rot_3d(px, py, pz, ax, ay, az):
    cy, sy = math.cos(ay), math.sin(ay); px, pz = px * cy + pz * sy, -px * sy + pz * cy
    cx, sx = math.cos(ax), math.sin(ax); py, pz = py * cx - pz * sx, py * sx + pz * cx
    cz, sz = math.cos(az), math.sin(az); return px * cz - py * sz, px * sz + py * cz, pz

def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); s.connect(('8.8.8.8', 80)); ip = s.getsockname()[0]; s.close(); return ip
    except Exception: return '127.0.0.1'

class NetLink:
    def __init__(self):
        self.mode = 'SOLO'; self.conn = None; self.sock = None; self.connected = False; self.status = 'OFFLINE'
        self.remote = {'x': 120.0, 'y': 20.0, 'roll': 0.0, 'pitch': 0.0, 'hp': 3, 'jet': 0, 'fire': False, 'score': 0}
        self.lock = threading.Lock()
    def close(self):
        self.connected = False; self.mode = 'SOLO'
        for s in (self.conn, self.sock):
            try:
                if s: s.close()
            except Exception: pass
        self.conn = self.sock = None; self.status = 'OFFLINE'
    def host(self, port=5555):
        self.close(); self.mode = 'HOST'; self.status = f'HOSTING ON {get_local_ip()}:{port} (WAITING...)'
        def _srv():
            try:
                srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM); srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
                srv.bind(('0.0.0.0', port)); srv.listen(1); self.sock = srv
                c, addr = srv.accept(); self.conn = c; self.connected = True; self.status = f'WINGMAN LINKED ({addr[0]})'
                self._recv_loop(c)
            except Exception as ex: self.status = f'HOST ERR: {ex}'
        threading.Thread(target=_srv, daemon=True).start()
    def join(self, ip, port=5555):
        self.close(); self.mode = 'CLIENT'; self.status = f'CONNECTING TO {ip}:{port}...'
        def _cli():
            try:
                c = socket.socket(socket.AF_INET, socket.SOCK_STREAM); c.settimeout(5.0); c.connect((ip, port)); c.settimeout(None)
                self.conn = c; self.connected = True; self.status = f'CONNECTED TO {ip}'
                self._recv_loop(c)
            except Exception: self.status = 'CONNECTION FAILED (CHECK IP / PORT)'
        threading.Thread(target=_cli, daemon=True).start()
    def _recv_loop(self, c):
        buf = ''
        while self.connected:
            try:
                data = c.recv(2048).decode('utf-8')
                if not data: break
                buf += data
                while '\n' in buf:
                    line, buf = buf.split('\n', 1)
                    if line.strip():
                        pkt = json.loads(line)
                        with self.lock: self.remote.update(pkt)
            except Exception: break
        self.connected = False; self.status = 'WINGMAN DISCONNECTED'
    def send(self, pkt):
        if self.connected and self.conn:
            try: self.conn.sendall((json.dumps(pkt) + '\n').encode('utf-8'))
            except Exception: self.connected = False

class SaveData:
    def __init__(self):
        self.data = {'highscore': 0, 'bank': 0, 'unlocked': [0], 'selected': 0, 'diff': 1, 'muted': False}
        if os.path.exists(SAVE_FILE):
            try: self.data.update(json.load(open(SAVE_FILE)))
            except Exception: pass
    def save(self):
        try: json.dump(self.data, open(SAVE_FILE, 'w'))
        except Exception: pass

class SoundBank:
    def __init__(self, save_obj):
        self.save_obj, self.enabled, self.beat_t, self.step = save_obj, False, 0.0, 0
        try:
            pygame.mixer.init(22050, -16, 1, 512); self.enabled = True
            self.coin = self._chord([780, 1170], 0.09, 0.18); self.pu = self._chord([520, 780, 1040], 0.24, 0.22)
            self.hit = self._sweep(220, 65, 0.28, 0.32); self.dash = self._sweep(280, 680, 0.12, 0.18)
            self.laser = self._sweep(1100, 320, 0.06, 0.11); self.missile = self._sweep(460, 160, 0.26, 0.22)
            self.tank_fire = self._sweep(150, 62, 0.15, 0.15); self.boom = self._sweep(145, 36, 0.28, 0.30)
            self.siren = self._sweep(440, 660, 0.45, 0.24); self.over = self._sweep(260, 55, 0.55, 0.34)
            self.click = self._chord([640, 960], 0.05, 0.14)
            self.bass = [self._chord([55, 110], 0.16, 0.10), self._chord([65, 130], 0.16, 0.10), self._chord([73, 146], 0.16, 0.10), self._chord([49, 98], 0.16, 0.10)]
        except Exception: pass
    def _sweep(self, s_hz, e_hz, dur, vol):
        sr, n = 22050, int(22050 * dur); buf = array.array('h')
        for i in range(n):
            p = i / max(1, n); f = s_hz + (e_hz - s_hz) * p
            w = math.sin(2.0 * math.pi * f * (i / sr)) + 0.35 * math.sin(4.0 * math.pi * f * (i / sr))
            buf.append(int(32767 * (1.0 - p) * vol * 0.75 * w))
        return pygame.mixer.Sound(buffer=buf)
    def _chord(self, freqs, dur, vol):
        sr, n = 22050, int(22050 * dur); buf = array.array('h')
        for i in range(n):
            p = i / max(1, n); s = sum(math.sin(2.0 * math.pi * f * (i / sr)) for f in freqs) / len(freqs)
            buf.append(int(32767 * (1.0 - p) * vol * s))
        return pygame.mixer.Sound(buffer=buf)
    def play(self, snd):
        if self.enabled and snd and not self.save_obj.data['muted']: snd.play()
    def tick_bgm(self, dt, active):
        if not active or not self.enabled or self.save_obj.data['muted']: return
        self.beat_t += dt
        if self.beat_t >= 0.28: self.beat_t = 0.0; self.play(self.bass[self.step % 4]); self.step += 1

class LiveWorldBackdrop:
    def __init__(self):
        self.hy = int(HEIGHT * 0.44 + (GROUND_Y * (FOV / Z_FAR)))
        self.clouds = [[random.uniform(0, WIDTH), random.uniform(70, self.hy - 110), random.randint(160, 290), random.uniform(0.4, 1.1)] for _ in range(10)]
        self.trees = [[random.choice([-1, 1]) * random.choice([random.uniform(165, 365), random.uniform(595, 1850)]), random.uniform(Z_NEAR, Z_FAR), random.uniform(38, 85)] for _ in range(55)]; self.props = [[random.choice([-1, 1]) * random.uniform(WORLD_W + 65, WORLD_W + 460), random.uniform(Z_NEAR, Z_FAR), random.uniform(55, 150)] for _ in range(30)]
        self.gz = 0.0; self.pulse = 0.0; self.ch_idx = -1; self.sky = None
    def set_chapter(self, idx):
        idx = idx % len(CHAPTERS)
        if idx == self.ch_idx: return
        self.ch_idx = idx; b = CHAPTERS[idx]
        self.sky = pygame.Surface((WIDTH, self.hy + 10))
        for y in range(self.hy + 10):
            t = min(1.0, y / max(1, self.hy))
            pygame.draw.line(self.sky, tuple(int(b['zenith'][i] + (b['horizon'][i] - b['zenith'][i]) * (t ** 1.3)) for i in range(3)), (0, y), (WIDTH, y))
        mf = [(0, self.hy)] + [(x, self.hy - (52 + int(38 * math.sin(x * 0.005) + 24 * math.cos(x * 0.013)))) for x in range(0, WIDTH + 80, 80)] + [(WIDTH, self.hy)]
        pygame.draw.polygon(self.sky, tuple(max(0, v - 38) for v in b['horizon']), mf)
    def update(self, spd, dt):
        self.gz = (self.gz + spd) % 180.0; self.pulse += dt * 2.2
        for c in self.clouds:
            c[0] -= c[3]
            if c[0] + c[2] < 0: c[0] = WIDTH + 40
        for tr in self.trees:
            tr[1] -= spd
            if tr[1] < Z_NEAR: tr[1], tr[0] = Z_FAR, random.choice([-1, 1]) * random.choice([random.uniform(165, 365), random.uniform(595, 1850)])
        for pr in self.props:
            pr[1] -= spd
            if pr[1] < Z_NEAR: pr[1], pr[0] = Z_FAR, random.choice([-1, 1]) * random.uniform(WORLD_W + 65, WORLD_W + 460)
    def draw(self, surf, cx, cy):
        b = CHAPTERS[self.ch_idx]; surf.blit(self.sky, (0, 0)); hy_3d = int(project_3d(0, GROUND_Y, Z_FAR, cx, cy)[1]); pygame.draw.rect(surf, b["horizon"], (0, self.hy, WIDTH, max(0, hy_3d - self.hy + 6))) if hy_3d > self.hy else None
        sx, sy = int(WIDTH * 0.72 - cx * 0.08), self.hy - 42
        rad = 54 + int(4 * math.sin(self.pulse))
        gl = pygame.Surface((360, 360), pygame.SRCALPHA)
        pygame.draw.circle(gl, (*b['sun'], 36), (180, 180), 140 + int(12 * math.sin(self.pulse)))
        surf.blit(gl, (sx - 180, sy - 180)); pygame.draw.circle(surf, b['sun'], (sx, sy), rad)
        # Animated anti-aircraft searchlight beams from horizon
        for idx_b, bx in enumerate((int(WIDTH * 0.25), int(WIDTH * 0.78))):
            ang = math.sin(self.pulse * 0.7 + idx_b * 2.0) * 0.45
            tx, ty = bx + math.sin(ang) * 420, self.hy - 320
            beam = pygame.Surface((WIDTH, self.hy), pygame.SRCALPHA)
            pygame.draw.polygon(beam, (*b['sun'], 22), [(bx - 12, self.hy), (bx + 12, self.hy), (tx + 55, ty), (tx - 55, ty)])
            surf.blit(beam, (0, 0))
        for x, y, w, _ in self.clouds:
            cl = pygame.Surface((w, 46), pygame.SRCALPHA); pygame.draw.ellipse(cl, (*b['sun'], 42), (0, 10, w, 32)); surf.blit(cl, (int(x), int(y)))
        for i in range(18):
            z1, z2, t = Z_FAR - (i / 18) * (Z_FAR - Z_NEAR), Z_FAR - ((i + 1) / 18) * (Z_FAR - Z_NEAR), i / 18
            col = tuple(int(b['g_far'][k] + (b['g_near'][k] - b['g_far'][k]) * t) for k in range(3))
            pygame.draw.polygon(surf, col, [project_3d(-4200, GROUND_Y, z1, cx, cy)[:2], project_3d(4200, GROUND_Y, z1, cx, cy)[:2], project_3d(4200, GROUND_Y, z2, cx, cy)[:2], project_3d(-4200, GROUND_Y, z2, cx, cy)[:2]])
        for rx_rd in (-480.0, 0.0, 480.0):
            rw_h = 85.0 if rx_rd != 0.0 else 135.0
            pygame.draw.polygon(surf, (32, 34, 42), [project_3d(rx_rd - rw_h, GROUND_Y, Z_NEAR, cx, cy)[:2], project_3d(rx_rd + rw_h, GROUND_Y, Z_NEAR, cx, cy)[:2], project_3d(rx_rd + rw_h, GROUND_Y, Z_FAR, cx, cy)[:2], project_3d(rx_rd - rw_h, GROUND_Y, Z_FAR, cx, cy)[:2]])
            for s_dir in (-1, 1):
                pygame.draw.line(surf, (215, 220, 230), project_3d(rx_rd + s_dir * rw_h, GROUND_Y, Z_NEAR, cx, cy)[:2], project_3d(rx_rd + s_dir * rw_h, GROUND_Y, Z_FAR, cx, cy)[:2], 2)
            for k in range(20):
                z1 = Z_NEAR + k * 180.0 - self.gz; z2 = z1 + 85.0
                if z1 >= Z_NEAR: pygame.draw.line(surf, (255, 210, 65), project_3d(rx_rd, GROUND_Y, z1, cx, cy)[:2], project_3d(rx_rd, GROUND_Y, z2, cx, cy)[:2], 2)
        for gx in range(-2400, 2401, 300): pygame.draw.line(surf, b['grid'], project_3d(gx, GROUND_Y, Z_NEAR, cx, cy)[:2], project_3d(gx, GROUND_Y, Z_FAR, cx, cy)[:2], 2 if abs(gx) <= WORLD_W else 1)
        for k in range(15):
            z = Z_NEAR + k * 180.0 - self.gz
            if z >= Z_NEAR: pygame.draw.line(surf, b['grid'], project_3d(-4200, GROUND_Y, z, cx, cy)[:2], project_3d(4200, GROUND_Y, z, cx, cy)[:2], 1)
        if self.ch_idx in (0, 2, 4, 5):
            leaf_c = (210, 238, 250) if self.ch_idx == 2 else ((65, 165, 58) if self.ch_idx == 5 else (34, 138, 52))
            for tx, tz, th in sorted(self.trees, key=lambda t: t[1], reverse=True):
                tb, tt, sc_t = project_3d(tx, GROUND_Y, tz, cx, cy)[0], project_3d(tx, GROUND_Y, tz, cx, cy)[1], project_3d(tx, GROUND_Y, tz, cx, cy)[2]
                ty_top = project_3d(tx, GROUND_Y - th * 1.35, tz, cx, cy)[1]
                tw = max(2, int(6 * sc_t))
                pygame.draw.line(surf, (92, 58, 34), (int(tb), int(tt)), (int(tb), int(ty_top)), tw)
                cr = max(4, int(th * 0.42 * sc_t))
                pygame.draw.circle(surf, tuple(max(0, v - 22) for v in leaf_c), (int(tb), int(ty_top + cr * 0.35)), cr)
                pygame.draw.circle(surf, leaf_c, (int(tb), int(ty_top - cr * 0.15)), int(cr * 0.82))
        for rx, rz, rh in sorted(self.props, key=lambda r: r[1], reverse=True):
            bx, by, sc = project_3d(rx, GROUND_Y, rz, cx, cy); w, h = max(8, int(rh * 0.9 * sc)), max(12, int(rh * 1.5 * sc))
            pts = [(bx - w, by), (bx - w * 0.6, by - h), (bx + w * 0.6, by - h), (bx + w, by)]
            pygame.draw.polygon(surf, b['rock'], pts); pygame.draw.polygon(surf, b['grid'], pts, 2)

class Particle3D:
    def __init__(self, x, y, z, col, spd=18.0, life=0.55):
        a1, a2, s = random.uniform(0, math.tau), random.uniform(-1.2, 1.2), random.uniform(spd * 0.3, spd)
        self.x, self.y, self.z, self.vx, self.vy, self.vz, self.col, self.life, self.ml = x, y, z, math.cos(a1)*math.cos(a2)*s, math.sin(a2)*s, math.sin(a1)*math.cos(a2)*s, col, life, life
    def update(self, dt):
        self.x += self.vx; self.y += self.vy; self.z += self.vz; self.vx *= 0.94; self.vy *= 0.94; self.vz *= 0.94; self.life -= dt
    def draw(self, surf, cx, cy):
        if self.life > 0 and self.z >= Z_NEAR:
            sx, sy, sc = project_3d(self.x, self.y, self.z, cx, cy)
            pygame.draw.circle(surf, self.col, (int(sx), int(sy)), max(2, int(10 * sc * (self.life / self.ml))))

class Laser3D:
    def __init__(self, x, y, z, vy=5.5, col=(80, 255, 245), vx=0.0): self.x, self.y, self.z, self.vy, self.col, self.vx = x, y, z, vy, col, vx
    def update(self): self.x += self.vx; self.y += self.vy; self.z += 78.0
    def draw(self, surf, cx, cy):
        x1, y1, sc = project_3d(self.x, self.y, self.z, cx, cy); x2, y2, _ = project_3d(self.x + self.vx * 1.4, self.y + self.vy * 1.4, self.z + 115.0, cx, cy); w = max(2, int(7 * sc))
        pygame.draw.line(surf, self.col, (x1, y1), (x2, y2), w + 2); pygame.draw.line(surf, (248, 250, 255), (x1, y1), (x2, y2), max(1, w // 2))

class HomingMissile3D:
    def __init__(self, x, y, z, target): self.x, self.y, self.z, self.target, self.life = x, y, z, target, 2.5
    def update(self, dt):
        self.life -= dt
        if self.target and self.target.hp > 0 and (self.target in getattr(self, "_pool", [self.target])):
            tx, ty, tz = self.target.x, self.target.y - (16 if hasattr(self.target, "is_boss") else 0), self.target.z
            d = max(1.0, math.sqrt((tx - self.x)**2 + (ty - self.y)**2 + (tz - self.z)**2))
            self.x += ((tx - self.x)/d)*44.0; self.y += ((ty - self.y)/d)*44.0; self.z += ((tz - self.z)/d)*54.0
        else: self.z += 58.0; self.y += 4.0
    def draw(self, surf, cx, cy):
        sx, sy, sc = project_3d(self.x, self.y, self.z, cx, cy); r = max(4, int(14 * sc))
        pygame.draw.circle(surf, (255, 140, 30), (int(sx), int(sy)), r + 3); pygame.draw.circle(surf, (255, 245, 200), (int(sx), int(sy)), r)

class TankShell3D:
    def __init__(self, x, y, z, tx, ty, tz, spd=14.5, col=None):
        self.x, self.y, self.z = x, y, z; d = max(1.0, math.sqrt((tx - x)**2 + (ty - y)**2 + (tz - z)**2))
        self.vx, self.vy, self.vz, self.col = ((tx - x)/d)*spd, ((ty - y)/d)*spd, ((tz - z)/d)*spd, col
    def update(self): self.x += self.vx; self.y += self.vy; self.z += self.vz
    def draw(self, surf, cx, cy):
        sx, sy, sc = project_3d(self.x, self.y, self.z, cx, cy); r = max(4, int(18 * sc))
        if self.col: x2, y2, _ = project_3d(self.x - self.vx * 2.2, self.y - self.vy * 2.2, self.z - self.vz * 2.2, cx, cy); pygame.draw.line(surf, self.col[0], (int(sx), int(sy)), (int(x2), int(y2)), max(3, int(9 * sc))); pygame.draw.line(surf, self.col[1], (int(sx), int(sy)), (int(x2), int(y2)), max(1, int(4 * sc)))
        else: pygame.draw.circle(surf, (255, 155, 30), (int(sx), int(sy)), r + 3); pygame.draw.circle(surf, (255, 55, 75), (int(sx), int(sy)), r)

class TankEnemy3D:
    def __init__(self, spd, is_boss=False, ch=0):
        self.is_boss, self.ch = is_boss, ch; self.x = 0.0 if is_boss else random.choice([-480.0, 0.0, 480.0])
        self.y, self.z = GROUND_Y, 1650.0 if is_boss else Z_FAR
        self.spd = 0.0 if is_boss else spd * 0.88; self.st = (2.2 + ch * 0.3) if is_boss else 0.0
        self.ft = 1.0; self.max_hp = (12 + getattr(self, "stage", 0) * 6) if is_boss else 2; self.hp = self.max_hp
    def update(self, dt):
        self.z -= self.spd; self.x += self.st
        if self.is_boss and abs(self.x) > 105.0: self.st *= -1
        self.ft -= dt
    def draw(self, surf, cx, cy, px, py):
        s = 2.5 if self.is_boss else 1.0; hw, hh, hd = 42.0*s, 38.0*s, 52.0*s
        hp = [(-hw,-hh,-hd),(hw,-hh,-hd),(hw,0,-hd),(-hw,0,-hd),(-hw,-hh,hd),(hw,-hh,hd),(hw,0,hd),(-hw,0,hd)]
        p = [project_3d(self.x + vx, self.y + vy, self.z + vz, cx, cy)[:2] for vx, vy, vz in hp]
        c_arm = [(130, 45, 75), (45, 65, 135), (65, 115, 145), (155, 50, 30)][self.ch % 4] if self.is_boss else (78, 92, 64)
        pygame.draw.polygon(surf, (35, 35, 40), [p[3],p[2],p[6],p[7]]); pygame.draw.polygon(surf, c_arm, [p[0],p[1],p[5],p[4]]); pygame.draw.polygon(surf, c_arm, [p[0],p[1],p[2],p[3]])
        for a, b in [(0,1),(1,2),(2,3),(3,0),(4,5),(5,6),(6,7),(7,4),(0,4),(1,5)]: pygame.draw.line(surf, (190, 205, 175), p[a], p[b], 2)
        tx, ty, sc = project_3d(self.x, self.y - hh - 8*s, self.z, cx, cy); tr = max(6, int(24 * s * sc))
        pygame.draw.ellipse(surf, (165, 80, 105) if self.is_boss else (105, 122, 86), (tx - tr, ty - tr * 0.65, tr * 2, tr * 1.3))
        bx, by, _ = project_3d(self.x + max(-55.0, min(55.0, (px - self.x) * 0.14)), self.y - hh - 8*s + max(-75.0, min(-38.0, (py - self.y) * 0.16)), self.z - 45.0*s, cx, cy)
        pygame.draw.line(surf, (45, 52, 40), (tx, ty), (bx, by), max(3, int(9 * s * sc))); pygame.draw.circle(surf, (255, 55, 75), (int(bx), int(by)), max(2, int(5 * s * sc)))

def _spit_normal(p0, p1, p2):
    ux, uy, uz = p1[0] - p0[0], p1[1] - p0[1], p1[2] - p0[2]
    vx, vy, vz = p2[0] - p0[0], p2[1] - p0[1], p2[2] - p0[2]
    nx, ny, nz = uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx
    l = math.hypot(nx, ny, nz)
    return (0.0, -1.0, 0.0) if l == 0 else (nx / l, ny / l, nz / l)

def _spit_shade(col, norm, ldir, spec_str=0.25):
    ndotl = max(0.0, norm[0] * ldir[0] + norm[1] * ldir[1] + norm[2] * ldir[2])
    sky_fill = max(0.0, -norm[1]) * 0.25
    inten = min(1.35, 0.36 + ndotl * 0.78 + sky_fill)
    sp = (ndotl ** 14) * spec_str * 255.0
    return (min(255, max(0, int(col[0] * inten + sp))), min(255, max(0, int(col[1] * inten + sp))), min(255, max(0, int(col[2] * inten + sp))))

def _build_spitfire_faces():
    OLIVE, EARTH, BELLY, SRED = (66, 82, 54), (98, 76, 52), (136, 158, 148), (188, 34, 30)
    CGLASS, CGLARE, RBLUE, RWHITE, RRED, EXH = (45, 95, 130), (175, 225, 250), (24, 52, 128), (238, 240, 242), (196, 32, 32), (48, 44, 42)
    faces = []
    stations = [
        (4.6, 0.34, 0.28, -0.28, SRED, SRED), (4.1, 0.56, 0.52, -0.48, OLIVE, BELLY),
        (2.8, 0.68, 0.66, -0.58, EARTH, BELLY), (1.4, 0.74, 0.74, -0.64, OLIVE, BELLY),
        (0.0, 0.72, 0.72, -0.62, EARTH, BELLY), (-1.6, 0.58, 0.62, -0.48, OLIVE, BELLY),
        (-3.4, 0.38, 0.46, -0.30, EARTH, BELLY), (-5.2, 0.16, 0.30, -0.14, OLIVE, BELLY),
    ]
    rings = []
    for z, w, yt, yb, tc, bc in stations:
        ring = [(0.0, yt, z), (w*0.72, yt*0.76, z), (w, 0.0, z), (w*0.72, yb*0.76, z), (0.0, yb, z), (-w*0.72, yb*0.76, z), (-w, 0.0, z), (-w*0.72, yt*0.76, z)]
        rings.append((ring, tc, bc))
    for i in range(len(rings) - 1):
        r0, tc, bc = rings[i]; r1, _, _ = rings[i + 1]
        for s in range(8):
            sn = (s + 1) % 8
            faces.append((r0[s], r0[sn], r1[sn], r1[s], tc if s in (0, 1, 6, 7) else bc, 0.25, False))
    cf, cmt, cr = (0.0, 0.74, 1.05), (0.0, 1.24, 0.15), (0.0, 0.66, -1.35)
    crf, crm, crr = (0.42, 0.72, 0.85), (0.46, 0.96, 0.05), (0.34, 0.64, -1.15)
    clf, clm, clr = (-0.42, 0.72, 0.85), (-0.46, 0.96, 0.05), (-0.34, 0.64, -1.15)
    faces += [
        (cf, crf, cmt, None, CGLARE, 0.85, False), (cf, cmt, clf, None, CGLASS, 0.85, False),
        (crf, crm, cmt, cf, CGLASS, 0.85, False), (clf, cf, cmt, clm, CGLARE, 0.85, False),
        (crm, crr, cr, cmt, CGLASS, 0.75, False), (clm, cmt, cr, clr, CGLASS, 0.75, False),
    ]
    for side in (-1.0, 1.0):
        wr_le, wr_te = (side*0.62, -0.18, 1.95), (side*0.60, -0.22, -0.45)
        wm_le, wm_te = (side*3.55, 0.06, 1.55), (side*3.50, 0.02, -0.25)
        wt_le, wt_te = (side*6.35, 0.34, 0.85), (side*6.20, 0.32, 0.05)
        if side > 0:
            faces.append((wr_le, wm_le, wm_te, wr_te, OLIVE, 0.22, True))
            faces.append((wm_le, wt_le, wt_te, wm_te, EARTH, 0.22, True))
        else:
            faces.append((wr_le, wr_te, wm_te, wm_le, EARTH, 0.22, True))
            faces.append((wm_le, wm_te, wt_te, wt_le, OLIVE, 0.22, True))
        rx, ry, rz = side * 4.25, 0.14, 0.62
        for rad, rcol in [(0.68, RBLUE), (0.44, RWHITE), (0.22, RRED)]:
            pts = [(rx + math.cos(k * math.pi / 4.0) * rad, ry + 0.02, rz + math.sin(k * math.pi / 4.0) * rad) for k in range(8)]
            faces += [(pts[0], pts[1], pts[2], pts[3], rcol, 0.1, True), (pts[0], pts[3], pts[4], pts[7], rcol, 0.1, True), (pts[4], pts[5], pts[6], pts[7], rcol, 0.1, True)]
        for e in range(4):
            ez, ex, ey = 3.5 - e * 0.42, side * 0.64, 0.16
            faces.append(((ex, ey+0.06, ez+0.12), (ex+side*0.16, ey+0.04, ez+0.06), (ex+side*0.16, ey-0.04, ez-0.06), (ex, ey-0.06, ez-0.12), EXH, 0.5, True))
        faces.append(((side*0.18, 0.14, -3.85), (side*2.15, 0.16, -4.25), (side*2.05, 0.16, -5.05), (side*0.14, 0.14, -5.15), OLIVE, 0.2, True))
    faces.append(((0.0, 0.28, -3.75), (0.0, 1.65, -4.45), (0.0, 1.52, -5.25), (0.0, 0.12, -5.35), EARTH, 0.2, True))
    faces += [
        ((0.02, 0.45, -4.25), (0.02, 1.15, -4.42), (0.02, 1.15, -4.62), (0.02, 0.45, -4.50), RRED, 0.1, True),
        ((0.02, 0.45, -4.50), (0.02, 1.15, -4.62), (0.02, 1.15, -4.82), (0.02, 0.45, -4.75), RWHITE, 0.1, True),
        ((0.02, 0.45, -4.75), (0.02, 1.15, -4.82), (0.02, 1.15, -5.02), (0.02, 0.45, -5.00), RBLUE, 0.1, True),
        ((-0.55, -0.58, 0.6), (0.55, -0.58, 0.6), (0.48, -0.82, -0.3), (-0.48, -0.82, -0.3), EXH, 0.25, True),
    ]
    return faces

SPITFIRE_MESH = _build_spitfire_faces()

def draw_jet_mesh(surf, x, y, z, roll, pitch, spec, cx, cy, shield=False, is_wingman=False):
    shx, shy, shsc = project_3d(x, GROUND_Y - 2, z, cx, cy)
    pygame.draw.ellipse(surf, (42, 28, 22), (shx - 48 * shsc, shy - 9 * shsc, 96 * shsc, 18 * shsc))
    if not is_wingman:
        rx_aim, ry_aim, rsc = project_3d(x, y + 45.0, z + 750.0, cx, cy)
        pygame.draw.circle(surf, spec['trim'], (int(rx_aim), int(ry_aim)), max(8, int(22 * rsc)), 2)
    m = spec.get('mesh', 'F16')
    if m == 'SPITFIRE':
        S_SCALE = 11.2
        prop_ang = pygame.time.get_ticks() * 0.042
        dyn_faces = list(SPITFIRE_MESH)
        tip = (0.0, 0.0, 5.45)
        c_ring = [(math.cos(k * math.pi / 4.0 + prop_ang) * 0.34, math.sin(k * math.pi / 4.0 + prop_ang) * 0.34, 4.6) for k in range(8)]
        for k in range(8):
            dyn_faces.append((tip, c_ring[k], c_ring[(k + 1) % 8], None, (188, 34, 30), 0.45, True))
        for b_i in range(3):
            ang = prop_ang + b_i * (2.0 * math.pi / 3.0)
            bx, by = math.cos(ang) * 1.65, math.sin(ang) * 1.65
            px, py_b = -math.sin(ang) * 0.14, math.cos(ang) * 0.14
            dyn_faces.append(((px*0.6, py_b*0.6, 4.92), (-px*0.6, -py_b*0.6, 4.92), (bx-px, by-py_b, 4.96), (bx+px, by+py_b, 4.96), (28, 30, 34), 0.5, True))
        def xform_pt(pt):
            # Convert Spitfire Y-up to Neon Rush Y-down, scale, rotate, and translate
            rx, ry, rz = rot_3d(pt[0] * S_SCALE, -pt[1] * S_SCALE, pt[2] * S_SCALE, pitch, 0.0, roll)
            wx, wy, wz = x + rx, y + ry, z + rz
            sx_p, sy_p, _ = project_3d(wx, wy, wz, cx, cy)
            return (sx_p, sy_p), wz, (wx, wy, wz)
        ldir = (0.45, -0.78, -0.42)
        ll = math.hypot(*ldir)
        ldir = tuple(c / ll for c in ldir)
        render_list = []
        for p0, p1, p2, p3, col, sp_str, dbl in dyn_faces:
            s0, z0, w0 = xform_pt(p0); s1, z1, w1 = xform_pt(p1); s2, z2, w2 = xform_pt(p2)
            norm = _spit_normal(w0, w1, w2)
            if not dbl and norm[2] > 0.18:
                continue
            lit = _spit_shade(col, norm, ldir, sp_str)
            if p3 is not None:
                s3, z3, _ = xform_pt(p3)
                render_list.append(((z0 + z1 + z2 + z3) * 0.25, [s0, s1, s2, s3], lit))
            else:
                render_list.append(((z0 + z1 + z2) / 3.0, [s0, s1, s2], lit))
        render_list.sort(key=lambda item: item[0], reverse=True)
        for _, poly, lit in render_list:
            pygame.draw.polygon(surf, lit, poly)
        if shield:
            sx, sy, sc = project_3d(x, y, z, cx, cy)
            pygame.draw.circle(surf, (40, 255, 210), (int(sx), int(sy)), int(62 * sc), 3)
        return
    if m == 'F22':
        wings = [(0,0,52),(54,4,-14),(22,2,-28),(-22,2,-28),(-54,4,-14)]
    elif m == 'SU57':
        wings = [(0,0,54),(58,3,-18),(26,1,-30),(-26,1,-30),(-58,3,-18)]
    elif m == 'A10':
        wings = [(0,2,44),(64,0,-4),(64,0,-18),(-64,0,-18),(-64,0,-4)]
    elif m == 'X29':
        wings = [(0,-1,52),(52,2,10),(22,1,-22),(-22,1,-22),(-52,2,10)]
    else:
        wings = [(0,0,50),(48,5,-18),(16,2,-24),(-16,2,-24),(-48,5,-18)]
    extra = [
        (0,-9,22), (0,-14,4), (0,-8,-24), (0,8,10), (0,7,-22),
        (16,-22,-28), (-16,-22,-28), (11,-3,-14), (-11,-3,-14)
    ]
    all_v = wings + extra
    p = [project_3d(x + rot_3d(vx,vy,vz,pitch,0.0,roll)[0], y + rot_3d(vx,vy,vz,pitch,0.0,roll)[1], z + rot_3d(vx,vy,vz,pitch,0.0,roll)[2], cx, cy)[:2] for vx,vy,vz in all_v]
    fl = random.uniform(34, 54)
    engs = [(-13, 1, -24), (13, 1, -24)] if m != 'F16' else [(0, 2, -26)]
    for ex, ey, ez in engs:
        rx, ry, rz = rot_3d(ex, ey, ez - fl * 0.38, pitch, 0.0, roll)
        fx, fy, fsc = project_3d(x + rx, y + ry, z + rz, cx, cy)
        pygame.draw.circle(surf, (45, 195, 255) if m in ('F22','SU57') else (255, 155, 45), (int(fx), int(fy)), max(5, int(12 * fsc)))
        pygame.draw.circle(surf, (248, 252, 255), (int(fx), int(fy)), max(2, int(5 * fsc)))
    b, w, d, g, tr = spec['body'], spec['wing'], spec['dark'], spec['glass'], spec['trim']
    pygame.draw.polygon(surf, w, [p[0], p[1], p[2], p[3], p[4]])
    pygame.draw.polygon(surf, d, [p[0], p[1], p[2], p[3], p[4]], 2)
    for idx_w in (1, 4):
        pygame.draw.circle(surf, tr, (int(p[idx_w][0]), int(p[idx_w][1])), 3)
    pygame.draw.polygon(surf, d, [p[0], p[8], p[9], p[12]])
    pygame.draw.polygon(surf, d, [p[0], p[8], p[9], p[13]])
    pygame.draw.polygon(surf, b, [p[0], p[5], p[6], p[12]])
    pygame.draw.polygon(surf, b, [p[0], p[5], p[6], p[13]])
    pygame.draw.polygon(surf, b, [p[6], p[7], p[12], p[13]])
    pygame.draw.polygon(surf, g, [p[5], p[6], (int((p[6][0]+p[12][0])*0.5), int((p[6][1]+p[12][1])*0.5)), (int((p[6][0]+p[13][0])*0.5), int((p[6][1]+p[13][1])*0.5))])
    pygame.draw.line(surf, (235, 248, 255), p[5], p[6], 2)
    if m == 'F16':
        pygame.draw.polygon(surf, d, [p[6], p[7], (int((p[10][0]+p[11][0])*0.5), int(p[10][1]))])
    else:
        pygame.draw.polygon(surf, d, [p[6], p[7], p[10]])
        pygame.draw.polygon(surf, d, [p[6], p[7], p[11]])
    if shield:
        sx, sy, sc = project_3d(x, y, z, cx, cy)
        pygame.draw.circle(surf, (40, 255, 210), (int(sx), int(sy)), int(62 * sc), 3)
    if m == 'SPITFIRE':
        nx, ny, nz = rot_3d(0, 0, 50, pitch, 0.0, roll)
        px_n, py_n, sc_n = project_3d(x + nx, y + ny, z + nz, cx, cy)
        pr = max(6, int(19 * sc_n))
        prop_s = pygame.Surface((pr * 2 + 4, pr * 2 + 4), pygame.SRCALPHA)
        pygame.draw.circle(prop_s, (220, 230, 240, 85), (pr + 2, pr + 2), pr)
        ang = pygame.time.get_ticks() * 0.045
        bx, by = math.cos(ang) * pr, math.sin(ang) * pr
        pygame.draw.line(prop_s, (40, 40, 45, 190), (pr + 2 - bx, pr + 2 - by), (pr + 2 + bx, pr + 2 + by), 3)
        surf.blit(prop_s, (int(px_n - pr - 2), int(py_n - pr - 2)))
        pygame.draw.circle(surf, (205, 45, 45), (int(px_n), int(py_n)), max(2, int(5 * sc_n)))
    if shield:
        sx, sy, sc = project_3d(x, y, z, cx, cy)
        pygame.draw.circle(surf, (40, 255, 210), (int(sx), int(sy)), int(62 * sc), 3)

class PlayerJet3D:
    def __init__(self, spec):
        self.spec = spec; self.x, self.y, self.z, self.vx, self.vy, self.roll, self.pitch = -90.0, 20.0, PLAYER_Z, 0.0, 0.0, 0.0, 0.0
        self.max_hp = spec['hp'] + 7; self.hp = self.max_hp
        self.invuln_t = self.shield_t = self.magnet_t = self.weapon_t = self.dash_cd = self.dash_t = self.fire_cd = self.missile_cd = self.dash_dx = self.dash_dy = 0.0
    def trigger_dash(self, dx, dy):
        if self.dash_cd <= 0 and (dx != 0 or dy != 0):
            d = math.hypot(dx, dy); self.dash_dx, self.dash_dy, self.dash_t, self.dash_cd = dx/d, dy/d, 0.14, 0.7; return True
        return False
    def update(self, keys, dt):
        dx = (-1.0 if (keys[pygame.K_LEFT] or keys[pygame.K_a]) else 0.0) + (1.0 if (keys[pygame.K_RIGHT] or keys[pygame.K_d]) else 0.0)
        dy = (-1.0 if (keys[pygame.K_UP] or keys[pygame.K_w]) else 0.0) + (1.0 if (keys[pygame.K_DOWN] or keys[pygame.K_s]) else 0.0)
        if dx != 0 and dy != 0: dx *= 0.7071; dy *= 0.7071
        for a in ('dash_cd', 'fire_cd', 'missile_cd', 'invuln_t', 'shield_t', 'magnet_t', 'weapon_t'):
            v = getattr(self, a)
            if v > 0: setattr(self, a, max(0.0, v - dt))
        spd = self.spec['spd']
        if self.dash_t > 0: self.dash_t = max(0.0, self.dash_t - dt); self.vx, self.vy = self.dash_dx * 29.0, self.dash_dy * 23.0
        else: self.vx += (dx * spd - self.vx) * 0.24; self.vy += (dy * (spd * 0.85) - self.vy) * 0.24
        self.x = max(-WORLD_W + 60, min(WORLD_W - 60, self.x + self.vx)); self.y = max(SKY_TOP_Y, min(GROUND_Y - 46, self.y + self.vy))
        self.roll += (-self.vx * 0.055 - self.roll) * 0.2; self.pitch += (-self.vy * 0.045 - self.pitch) * 0.2
    def draw(self, surf, cx, cy):
        if self.invuln_t > 0 and int(self.invuln_t * 16) % 2 == 0: return
        draw_jet_mesh(surf, self.x, self.y, self.z, self.roll, self.pitch, self.spec, cx, cy, shield=(self.shield_t > 0))

class Pickup3D:
    def __init__(self, spd, kind='COIN'): self.kind, self.z, self.spd, self.x, self.y, self.spin = kind, random.uniform(1300, 2400), spd * 0.92, random.uniform(-WORLD_W + 90, WORLD_W - 90), random.uniform(SKY_TOP_Y + 60, GROUND_Y - 80), random.uniform(0, 6.28)
    def update(self, pl):
        self.spin += 0.08
        if self.kind == 'COIN' and pl.magnet_t > 0:
            d = math.sqrt((pl.x - self.x)**2 + (pl.y - self.y)**2 + (pl.z - self.z)**2)
            if 0 < d < 540.0: self.x += ((pl.x - self.x)/d)*18.0; self.y += ((pl.y - self.y)/d)*18.0; self.z += ((pl.z - self.z)/d)*26.0; return
        self.z -= self.spd
    def draw(self, surf, cx, cy):
        sx, sy, sc = project_3d(self.x, self.y, self.z, cx, cy); r = max(5, int(26 * sc))
        if self.kind == 'COIN':
            w = max(3, int(r * abs(math.cos(self.spin)))); rect = pygame.Rect(int(sx - w), int(sy - r), w * 2, r * 2)
            pygame.draw.ellipse(surf, (255, 215, 40), rect); pygame.draw.ellipse(surf, (248, 250, 255), rect, 2)
        else:
            col = (65, 245, 115) if self.kind == 'REPAIR' else ((80, 255, 245) if self.kind == 'TRIPLE' else (40, 255, 210))
            pts = [(sx, sy - r), (sx + r, sy), (sx, sy + r), (sx - r, sy)]; pygame.draw.polygon(surf, (15, 45, 65), pts); pygame.draw.polygon(surf, col, pts, 2)

def draw_tactical_board(screen, game):
    # Sleek upper & lower cockpit telemetry frame
    top_bar = pygame.Surface((WIDTH, 76), pygame.SRCALPHA); top_bar.fill((8, 12, 24, 195))
    pygame.draw.line(top_bar, (0, 220, 255, 160), (0, 74), (WIDTH, 74), 2); screen.blit(top_bar, (0, 0))
    game.pill(24, 14, 185, 46, f'SCORE  {game.score}', (248, 250, 255))
    game.pill(222, 14, 175, 46, f'COINS  {game.run_coins}', (255, 215, 40))
    game.pill(410, 14, 165, 46, f'COMBO x{game.combo}', (255, 215, 40) if game.combo > 1 else (180, 195, 215))
    game.pill(588, 14, 210, 46, 'ARMOR  ' + ('# ' * game.player.hp), (65, 245, 115) if game.player.hp > 1 else (255, 55, 75))
    ms_txt = 'MISSILE [E] READY' if game.player.missile_cd <= 0 else f'MISSILE {game.player.missile_cd:.1f}s'
    game.pill(812, 14, 225, 46, ms_txt, (255, 155, 30) if game.player.missile_cd <= 0 else (180, 195, 215))
    w_lvl = getattr(game.player, "fire_lvl", 1) if game.player.weapon_t > 0 else 1; game.pill(1050, 14, 185, 46, f"GUN LV.{w_lvl}" + (f" ({game.player.weapon_t:.0f}s)" if w_lvl > 1 else ""), (255, 65, 220) if w_lvl == 4 else ((255, 110, 40) if w_lvl == 3 else ((80, 255, 245) if w_lvl == 2 else (180, 195, 215)))); ch_name = 'BOSS RUSH MODE' if game.boss_rush else CHAPTERS[game.chapter % len(CHAPTERS)]['name']
    game.pill(WIDTH - 340, 14, 316, 46, ch_name, (0, 220, 255))
    if game.boss:
        bw = 540; bx = WIDTH // 2 - bw // 2; pygame.draw.rect(screen, (30, 12, 24), (bx, 90, bw, 20), border_radius=10)
        pygame.draw.rect(screen, (255, 55, 75), (bx, 90, int(bw * max(0.0, game.boss.hp / game.boss.max_hp)), 20), border_radius=10)
        bt = game.f_sm.render(CHAPTERS[game.chapter % len(CHAPTERS)]['boss'], True, (248, 250, 255)); screen.blit(bt, bt.get_rect(center=(WIDTH // 2, 122)))
    # Bottom-right 3D Tactical Radar Minimap
    rw, rh = 220, 150; rx, ry = WIDTH - rw - 24, HEIGHT - rh - 24
    rad = pygame.Surface((rw, rh), pygame.SRCALPHA); pygame.draw.rect(rad, (8, 16, 32, 205), (0, 0, rw, rh), border_radius=14)
    pygame.draw.rect(rad, (0, 220, 255, 160), (0, 0, rw, rh), 2, border_radius=14)
    pygame.draw.line(rad, (0, 140, 180, 90), (rw // 2, 8), (rw // 2, rh - 8), 1)
    px_m = int(rw * 0.5 + (game.player.x / WORLD_W) * (rw * 0.42))
    pygame.draw.circle(rad, (0, 255, 210), (px_m, rh - 20), 5)
    if game.net.connected:
        wx_m = int(rw * 0.5 + (game.net.remote['x'] / WORLD_W) * (rw * 0.42))
        pygame.draw.circle(rad, (255, 120, 220), (wx_m, rh - 20), 5)
    for ej in game.ejets:
        ex_m = int(rw * 0.5 + (ej.x / WORLD_W) * (rw * 0.42))
        ez_m = int((rh - 24) * (1.0 - min(1.0, ej.z / Z_FAR))) + 10
        pygame.draw.polygon(rad, (255, 200, 45), [(ex_m, ez_m - 4), (ex_m + 4, ez_m + 3), (ex_m - 4, ez_m + 3)])
    for tk in game.tanks:
        tx_m = int(rw * 0.5 + (tk.x / WORLD_W) * (rw * 0.42))
        tz_m = int((rh - 24) * (1.0 - min(1.0, tk.z / Z_FAR))) + 10
        pygame.draw.circle(rad, (255, 65, 85), (tx_m, tz_m), 6 if tk.is_boss else 3)
    screen.blit(rad, (rx, ry))

class EnemyJet3D:
    def __init__(self, spd, ch=0):
        self.x, self.y, self.z = random.uniform(-340, 340), random.uniform(-145, -35), random.uniform(850, 1650)
        self.spd, self.hp, self.ft = spd * random.uniform(1.1, 1.4), 2 + (ch % 4), random.uniform(0.45, 0.9)
        self.vx, self.vy = random.choice([-1.0, 1.0]) * random.uniform(110, 195), random.uniform(-35, 35)
        self.roll = -0.45 if self.vx > 0 else 0.45
        self.spec = JETS[(ch + random.randint(0, 4)) % 5]
    def update(self, dt):
        self.z -= self.spd * 34.0 * dt; self.x += self.vx * dt; self.y += self.vy * dt; self.ft -= dt
        if abs(self.x) > 360: self.vx = -self.vx; self.roll = -self.roll
        if self.y < -165 or self.y > -20: self.vy = -self.vy
    def draw(self, surf, cx, cy):
        draw_jet_mesh(surf, self.x, self.y, self.z, self.roll, 0.08, self.spec, cx, cy, is_wingman=True)

class OnlineRushGame:
    def __init__(self):
        pygame.mixer.pre_init(44100, -16, 2, 512)
        pygame.init()
        pygame.mixer.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)
        pygame.display.set_caption('NEON DROP: RUSH 3D - ONLINE SQUADRON EDITION')
        self.clock = pygame.time.Clock(); self.save = SaveData(); self.save.data["muted"] = False; self.sounds = SoundBank(self.save); self.net = NetLink(); self.world = LiveWorldBackdrop(); self.world.set_chapter(0)
        self.f_title = pygame.font.SysFont('segoeui', 80, bold=True); self.f_lg = pygame.font.SysFont('segoeui', 36, bold=True)
        self.f_hud = pygame.font.SysFont('segoeui', 21, bold=True); self.f_sm = pygame.font.SysFont('segoeui', 17, bold=True)
        self.state = 'MENU'; self.menu_idx = 0; self.hangar_idx = self.save.data['selected']; self.ip_input = '127.0.0.1'; self.boss_rush = False; self.start_map = 2
        self.save_msg_t = 0.0
        self.reset_run()

    def reset_run(self, boss_rush=False):
        self.boss_rush = boss_rush; spec = JETS[self.save.data['selected']]; self.player = PlayerJet3D(spec)
        if self.net.mode == 'CLIENT': self.player.x = 90.0
        self.tanks, self.ejets, self.shells, self.pickups, self.lasers, self.missiles, self.parts = list(), list(), list(), list(), list(), list(), list()
        self.boss = None; self.stage = 0; self.chapter = getattr(self, "start_map", 0); self.next_boss = 0 if boss_rush else 90; self.score = self.run_coins = self.streak = 0; self.combo = 1
        self.tank_t = self.jet_t = self.coin_t = self.pu_t = 0.0; self.world.set_chapter(self.chapter)

    def save_progress(self):
        self.save.data['run_save'] = {
            'boss_rush': self.boss_rush, 'stage': getattr(self, "stage", 0), 'chapter': self.chapter, 'next_boss': self.next_boss,
            'score': self.score, 'run_coins': self.run_coins, 'combo': self.combo, 'streak': self.streak,
            'hp': self.player.hp, 'x': self.player.x, 'y': self.player.y, 'jet': self.save.data['selected']
        }
        self.save.save()
        self.save_msg_t = 2.2

    def load_progress(self):
        rs = self.save.data.get('run_save')
        if not rs: return False
        self.save.data['selected'] = rs.get('jet', self.save.data['selected'])
        self.reset_run(rs.get('boss_rush', False))
        self.chapter = rs.get('chapter', 0); self.world.set_chapter(self.chapter)
        self.next_boss = rs.get('next_boss', 35); self.score = rs.get('score', 0)
        self.run_coins = rs.get('run_coins', 0); self.combo = rs.get('combo', 1); self.streak = rs.get('streak', 0)
        self.player.hp = max(1, min(self.player.max_hp, rs.get('hp', self.player.max_hp)))
        self.player.x = rs.get('x', -90.0); self.player.y = rs.get('y', 20.0)
        self.save_msg_t = 2.2
        return True

    def burst(self, x, y, z, col, n=26):
        for _ in range(n): self.parts.append(Particle3D(x, y, z, col))

    def hit_player(self):
        if self.player.invuln_t > 0 or self.player.dash_t > 0: return
        if self.player.shield_t > 0: self.player.shield_t = 0.0; self.player.invuln_t = 0.8; self.sounds.play(self.sounds.hit); self.burst(self.player.x, self.player.y, self.player.z, (40, 255, 210), 24); return
        self.player.hp -= 1; self.player.invuln_t = 1.2; self.sounds.play(self.sounds.hit); self.burst(self.player.x, self.player.y, self.player.z, (255, 55, 75), 30)
        if self.player.hp <= 0:
            self.sounds.play(self.sounds.over); self.state = 'GAME_OVER'
            self.save.data['highscore'] = max(self.save.data['highscore'], self.score); self.save.data['bank'] += self.run_coins
            self.save.data['run_save'] = None; self.save.save()
    def update_play(self, dt):
        keys = pygame.key.get_pressed(); self.player.update(keys, dt); firing = False
        if keys[pygame.K_SPACE] and self.player.fire_cd <= 0:
            self.player.fire_cd = self.player.spec['fire']; firing = True
            b_col = (255, 215, 60) if self.player.spec.get('mesh') == 'SPITFIRE' else (80, 255, 245)
            self.lasers.append(Laser3D(self.player.x - 22, self.player.y + 6, self.player.z + 15, 5.5, b_col))
            self.lasers.append(Laser3D(self.player.x + 22, self.player.y + 6, self.player.z + 15, 5.5, b_col))
            if self.player.weapon_t > 0: self.lasers.append(Laser3D(self.player.x, self.player.y, self.player.z + 25, 6.3, b_col))
            self.sounds.play(self.sounds.laser)
        if self.net.connected:
            self.net.send({'x': self.player.x, 'y': self.player.y, 'roll': self.player.roll, 'pitch': self.player.pitch, 'hp': self.player.hp, 'jet': self.save.data['selected'], 'fire': firing, 'score': self.score})
            with self.net.lock: rm = dict(self.net.remote)
            if rm.get('fire') and random.random() < 0.45:
                self.lasers.append(Laser3D(rm['x'] - 20, rm['y'] + 6, PLAYER_Z + 15, 5.5, (255, 120, 220)))
                self.lasers.append(Laser3D(rm['x'] + 20, rm['y'] + 6, PLAYER_Z + 15, 5.5, (255, 120, 220)))
        d_mult = [0.85, 1.0, 1.25][self.save.data['diff']]; lv = self.score // 15
        spd = min(46.0, (20.0 + lv * 1.8) * d_mult); self.world.update(spd, dt); self.sounds.tick_bgm(dt, True)
        if self.boss is None and self.score >= self.next_boss:
            self.boss = TankEnemy3D(spd, is_boss=True, ch=self.chapter); self.boss.max_hp = 12 + getattr(self, "stage", 0) * 8; self.boss.hp = self.boss.max_hp; self.tanks.append(self.boss); self.sounds.play(self.sounds.siren)
        self.tank_t += dt
        if not self.boss_rush and self.boss is None and self.tank_t >= max(0.45, (1.9 - getattr(self, "stage", 0) * 0.35) / d_mult):
            self.tank_t = 0.0; self.tanks.append(TankEnemy3D(spd, False, self.chapter))
        self.coin_t += dt
        if self.coin_t >= 0.08: self.coin_t = 0.0; self.pickups.append(Pickup3D(spd, "COIN"))
        self.pu_t += dt
        if self.pu_t >= 0.85:
            self.pu_t = 0.0
            if random.random() < 0.96: self.pickups.append(Pickup3D(spd, random.choice(["TRIPLE", "TRIPLE", "SHIELD", "MAGNET"] + (["REPAIR"] if self.player.hp < self.player.max_hp else list()))))
        self.jet_t += dt
        if self.jet_t >= max(0.50, 1.75 - getattr(self, "stage", 0) * 0.32):
            self.jet_t = 0.0
            for _ in range(1 + min(2, getattr(self, "stage", 0) // 2)):
                ej_n = EnemyJet3D(spd * (1.0 + getattr(self, "stage", 0) * 0.14), self.chapter); ej_n.hp = 2 + (getattr(self, "stage", 0) // 2); self.ejets.append(ej_n)
        for ej in list(self.ejets):
            ej.update(dt)
            if ej.ft <= 0 and ej.z > PLAYER_Z + 180:
                ej.ft = max(0.45, 1.45 - getattr(self, "stage", 0) * 0.24); b_spd = min(38.0, 15.0 + getattr(self, "stage", 0) * 4.2)
                self.shells.append(TankShell3D(ej.x, ej.y + 8, ej.z - 25, self.player.x, self.player.y, self.player.z, b_spd, ((190, 60, 255), (120, 245, 255))))
                if getattr(self, "stage", 0) >= 2: self.shells.append(TankShell3D(ej.x + 18, ej.y + 8, ej.z - 25, self.player.x + 28, self.player.y, self.player.z, b_spd, ((190, 60, 255), (120, 245, 255))))
                self.sounds.play(self.sounds.tank_fire)
            if abs(ej.z - self.player.z) < 42 and abs(ej.x - self.player.x) < 48 and abs(ej.y - self.player.y) < 32:
                self.ejets.remove(ej); self.hit_player(); continue
            if ej.z < Z_NEAR: self.ejets.remove(ej)
        for b in list(self.lasers):
            for ej in list(self.ejets):
                if abs(b.z - ej.z) < 85 and abs(b.x - ej.x) < 55 and abs(b.y - ej.y) < 38:
                    ej.hp -= 1; self.burst(b.x, b.y, b.z, (255, 185, 45), 14)
                    if ej.hp <= 0: pk=Pickup3D(24.0, random.choice(["TRIPLE","COIN","SHIELD","MAGNET","REPAIR"])); pk.x, pk.y, pk.z = ej.x, ej.y, ej.z; self.pickups.append(pk); self.ejets.remove(ej); self.score += 5; self.run_coins += 30; self.save.data["bank"] += 30; self.save.save(); self.sounds.play(self.sounds.boom); self.burst(ej.x, ej.y, ej.z, (255, 130, 35), 34)
                    if b in self.lasers: self.lasers.remove(b)
                    break
        for tk in list(self.tanks):
            tk.update(dt)
            if tk.ft <= 0 and tk.z > PLAYER_Z + 220:
                tk.ft = max(0.85, (2.0 - lv * 0.08) / d_mult)
                self.shells.append(TankShell3D(tk.x, tk.y - (60 if tk.is_boss else 28), tk.z, self.player.x, self.player.y, self.player.z, min(30.0, 14.5 + self.stage * 2.6))); self.sounds.play(self.sounds.tank_fire)
            if tk.z < Z_NEAR: self.tanks.remove(tk)
        for m in list(self.missiles):
            m.update(dt)
            if m.life <= 0 or m.z > Z_FAR: self.missiles.remove(m); continue
            if m not in self.missiles: continue
            for ej in list(self.ejets):
                if abs(m.z - ej.z) < 95 and abs(m.x - ej.x) < 65 and abs(m.y - ej.y) < 48:
                    ej.hp -= 4; self.burst(m.x, m.y, m.z, (255, 155, 30), 28); self.sounds.play(self.sounds.boom); self.missiles.remove(m)
                    if ej.hp <= 0: pk=Pickup3D(24.0, random.choice(["TRIPLE","COIN","SHIELD","MAGNET","REPAIR"])); pk.x, pk.y, pk.z = ej.x, ej.y, ej.z; self.pickups.append(pk); self.ejets.remove(ej); self.score += 5; self.run_coins += 30; self.save.data["bank"] += 30; self.save.save(); self.burst(ej.x, ej.y, ej.z, (255, 130, 35), 34)
                    break
            for tk in list(self.tanks):
                if abs(m.z - tk.z) < 95 and abs(m.x - tk.x) < (110 if tk.is_boss else 65):
                    tk.hp -= 4; self.burst(m.x, m.y, m.z, (255, 155, 30), 28); self.sounds.play(self.sounds.boom); self.missiles.remove(m)
                    if tk.hp <= 0:
                        pk=Pickup3D(24.0, random.choice(["TRIPLE","COIN","SHIELD","MAGNET","REPAIR"])); pk.x, pk.y, pk.z = tk.x, tk.y - 35, tk.z; self.pickups.append(pk); self.tanks.remove(tk); self.score += (25 if tk.is_boss else 3)
                        if tk.is_boss: self.boss = None; self.stage += 1; self.chapter += 1; self.next_boss = self.score if self.boss_rush else self.score + 90; self.world.set_chapter(self.chapter); self.save_progress()
                    break
        for b in list(self.lasers):
            b.update()
            if b.z > Z_FAR or b.y > GROUND_Y:
                if b in self.lasers: self.lasers.remove(b)
                continue
            for tk in list(self.tanks):
                rad_x = 110 if tk.is_boss else 55
                if abs(b.z - tk.z) < 85 and abs(b.x - tk.x) < rad_x and abs(b.y - (tk.y - 25)) < (75 if tk.is_boss else 38):
                    tk.hp -= 1; self.burst(b.x, b.y, b.z, (255, 155, 30), 12)
                    if tk.hp <= 0:
                        pk=Pickup3D(24.0, random.choice(["TRIPLE","COIN","SHIELD","MAGNET","REPAIR"])); pk.x, pk.y, pk.z = tk.x, tk.y - 35, tk.z; self.pickups.append(pk); self.tanks.remove(tk); self.score += (25 if tk.is_boss else 3); self.sounds.play(self.sounds.boom); self.burst(tk.x, tk.y - 20, tk.z, (255, 155, 30), 36)
                        if tk.is_boss: self.boss = None; self.stage += 1; self.chapter += 1; self.next_boss = self.score if self.boss_rush else self.score + 90; self.world.set_chapter(self.chapter); self.save_progress()
                    if b in self.lasers: self.lasers.remove(b)
                    break
        for sh in list(self.shells):
            sh.update()
            if abs(sh.z - self.player.z) < 38 and abs(sh.x - self.player.x) < 38 and abs(sh.y - self.player.y) < 28: self.shells.remove(sh); self.hit_player()
            elif sh.z < Z_NEAR or sh.y < SKY_TOP_Y - 80: self.shells.remove(sh)
        for p in list(self.pickups):
            p.update(self.player)
            if abs(p.z - self.player.z) < 46 and abs(p.x - self.player.x) < 52 and abs(p.y - self.player.y) < 38:
                if p.kind == 'COIN':
                    self.score += 1 * self.combo; self.run_coins += 1; self.streak += 1
                    if self.streak % 3 == 0: self.combo = min(5, self.combo + 1)
                    self.sounds.play(self.sounds.coin); self.burst(p.x, p.y, p.z, (255, 215, 40), 16)
                elif p.kind == 'SHIELD': self.player.shield_t = 6.0; self.sounds.play(self.sounds.pu)
                elif p.kind == 'MAGNET': self.player.magnet_t = 6.0; self.sounds.play(self.sounds.pu)
                elif p.kind == 'TRIPLE': self.player.weapon_t = 6.0; self.sounds.play(self.sounds.pu)
                elif p.kind == 'REPAIR': self.player.hp = min(self.player.max_hp, self.player.hp + 1); self.sounds.play(self.sounds.pu)
                self.pickups.remove(p)
            elif p.z < Z_NEAR:
                if p.kind == 'COIN': self.streak = 0; self.combo = 1
                self.pickups.remove(p)
        for pt in list(self.parts):
            pt.update(dt)
            if pt.life <= 0: self.parts.remove(pt)
    def pill(self, x, y, w, h, txt, col):
        bx = pygame.Surface((w, h), pygame.SRCALPHA); pygame.draw.rect(bx, (14, 20, 38, 200), (0, 0, w, h), border_radius=14); pygame.draw.rect(bx, (*col[:3], 160), (0, 0, w, h), 2, border_radius=14)
        self.screen.blit(bx, (x, y)); t = self.f_hud.render(txt, True, col); self.screen.blit(t, t.get_rect(center=(x + w // 2, y + h // 2)))

    def draw_play(self):
        cx, cy = self.player.x * 0.32, self.player.y * 0.25
        if self.state != 'PLAYING': self.world.update(10.0, 1/60)
        self.world.draw(self.screen, cx, cy)
        for ej in sorted(self.ejets, key=lambda j: j.z, reverse=True): ej.draw(self.screen, cx, cy)
        for tk in sorted(self.tanks, key=lambda t: t.z, reverse=True): tk.draw(self.screen, cx, cy, self.player.x, self.player.y)
        for p in sorted(self.pickups, key=lambda i: i.z, reverse=True): p.draw(self.screen, cx, cy)
        for sh in self.shells: sh.draw(self.screen, cx, cy)
        for m in self.missiles: m.draw(self.screen, cx, cy)
        for b in self.lasers: b.draw(self.screen, cx, cy)
        for pt in self.parts: pt.draw(self.screen, cx, cy)
        if self.net.connected:
            with self.net.lock: rm = dict(self.net.remote)
            draw_jet_mesh(self.screen, rm['x'], rm['y'], PLAYER_Z, rm['roll'], rm['pitch'], JETS[rm['jet'] % len(JETS)], cx, cy, is_wingman=True)
        self.player.draw(self.screen, cx, cy); draw_tactical_board(self.screen, self)
        if self.save_msg_t > 0: self.pill(WIDTH // 2 - 160, 92, 320, 42, 'PROGRESS SAVED!', (65, 245, 115))

    def run(self):
        running = True
        while running:
            dt = self.clock.tick(FPS) / 1000.0
            if self.save_msg_t > 0: self.save_msg_t = max(0.0, self.save_msg_t - dt)
            for e in pygame.event.get():
                if e.type == pygame.QUIT: running = False
                elif e.type == pygame.KEYDOWN:
                    if self.state == 'MENU':
                        if e.key in (pygame.K_UP, pygame.K_w): self.menu_idx = (self.menu_idx - 1) % 8; self.sounds.play(self.sounds.click)
                        elif e.key in (pygame.K_DOWN, pygame.K_s): self.menu_idx = (self.menu_idx + 1) % 8; self.sounds.play(self.sounds.click)
                        elif e.key in (pygame.K_LEFT, pygame.K_a) and self.menu_idx == 5: self.start_map = (self.start_map - 1) % len(CHAPTERS); self.sounds.play(self.sounds.click)
                        elif e.key in (pygame.K_RIGHT, pygame.K_d) and self.menu_idx == 5: self.start_map = (self.start_map + 1) % len(CHAPTERS); self.sounds.play(self.sounds.click)
                        elif e.key in (pygame.K_RETURN, pygame.K_SPACE):
                            self.sounds.play(self.sounds.click)
                            if self.menu_idx == 0 and self.load_progress(): self.state = 'PLAYING'
                            elif self.menu_idx == 1: self.reset_run(False); self.state = 'PLAYING'
                            elif self.menu_idx == 2: self.reset_run(True); self.state = 'PLAYING'
                            elif self.menu_idx == 3: self.state = 'MULTI'
                            elif self.menu_idx == 4: self.state = 'HANGAR'
                            elif self.menu_idx == 5: self.start_map = (self.start_map + 1) % len(CHAPTERS)
                            elif self.menu_idx == 6: self.save.data['diff'] = (self.save.data['diff'] + 1) % 3; self.save.save()
                            elif self.menu_idx == 7: running = False
                    elif self.state == 'MULTI':
                        if e.key == pygame.K_h: self.net.host(5555); self.sounds.play(self.sounds.pu)
                        elif e.key == pygame.K_j: hp_s = self.ip_input.split(":"); self.net.join(hp_s[0], int(hp_s[1]) if len(hp_s) > 1 and hp_s[1].isdigit() else 5555); self.sounds.play(self.sounds.pu)
                        elif e.key == pygame.K_RETURN: self.reset_run(False); self.state = 'PLAYING'
                        elif e.key == pygame.K_BACKSPACE: self.ip_input = self.ip_input[:-1]
                        elif e.key == pygame.K_ESCAPE: self.state = 'MENU'
                        elif e.unicode and e.unicode in '0123456789.:abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ-' and len(self.ip_input) < 45: self.ip_input += e.unicode
                    elif self.state == 'HANGAR':
                        if e.key in (pygame.K_LEFT, pygame.K_a): self.hangar_idx = (self.hangar_idx - 1) % len(JETS); self.sounds.play(self.sounds.click)
                        elif e.key in (pygame.K_RIGHT, pygame.K_d): self.hangar_idx = (self.hangar_idx + 1) % len(JETS); self.sounds.play(self.sounds.click)
                        elif e.key in (pygame.K_LEFT, pygame.K_a) and self.menu_idx == 5: self.start_map = (self.start_map - 1) % len(CHAPTERS); self.sounds.play(self.sounds.click)
                        elif e.key in (pygame.K_RIGHT, pygame.K_d) and self.menu_idx == 5: self.start_map = (self.start_map + 1) % len(CHAPTERS); self.sounds.play(self.sounds.click)
                        elif e.key in (pygame.K_RETURN, pygame.K_SPACE):
                            j = JETS[self.hangar_idx]
                            if self.hangar_idx in self.save.data['unlocked']: self.save.data['selected'] = self.hangar_idx; self.save.save(); self.sounds.play(self.sounds.pu)
                            elif self.save.data['bank'] >= j['cost']: self.save.data['bank'] -= j['cost']; self.save.data['unlocked'].append(self.hangar_idx); self.save.data['selected'] = self.hangar_idx; self.save.save(); self.sounds.play(self.sounds.pu)
                        elif e.key == pygame.K_ESCAPE: self.state = 'MENU'
                    elif self.state == 'PLAYING':
                        if e.key in (pygame.K_ESCAPE, pygame.K_p): self.state = 'PAUSED'
                        elif e.key == pygame.K_F5: self.save_progress(); self.sounds.play(self.sounds.pu)
                        elif e.key == pygame.K_c: self.chapter = (self.chapter + 1) % len(CHAPTERS); self.world.set_chapter(self.chapter); self.sounds.play(self.sounds.pu)
                        elif e.key == pygame.K_m: self.save.data['muted'] = not self.save.data['muted']; self.save.save()
                        elif e.key == pygame.K_e and self.player.missile_cd <= 0 and (self.tanks or self.ejets):
                            self.player.missile_cd = 3.0; tgt = min(self.tanks + self.ejets, key=lambda t: t.z)
                            self.missiles.append(HomingMissile3D(self.player.x, self.player.y + 10, self.player.z + 20, tgt)); self.sounds.play(self.sounds.missile)
                        elif e.key in (pygame.K_LSHIFT, pygame.K_RSHIFT):
                            k = pygame.key.get_pressed()
                            dx = (-1 if (k[pygame.K_LEFT] or k[pygame.K_a]) else 0) + (1 if (k[pygame.K_RIGHT] or k[pygame.K_d]) else 0)
                            dy = (-1 if (k[pygame.K_UP] or k[pygame.K_w]) else 0) + (1 if (k[pygame.K_DOWN] or k[pygame.K_s]) else 0)
                            if self.player.trigger_dash(dx, dy): self.sounds.play(self.sounds.dash); self.burst(self.player.x, self.player.y, self.player.z, (0, 220, 255), 16)
                    elif self.state == 'PAUSED':
                        if e.key in (pygame.K_ESCAPE, pygame.K_p): self.state = 'PLAYING'
                        elif e.key == pygame.K_s: self.save_progress(); self.sounds.play(self.sounds.pu); self.state = 'MENU'
                        elif e.key == pygame.K_c: self.chapter = (self.chapter + 1) % len(CHAPTERS); self.world.set_chapter(self.chapter); self.sounds.play(self.sounds.pu)
                        elif e.key == pygame.K_m: self.state = 'MENU'
                    elif self.state == 'GAME_OVER':
                        if e.key in (pygame.K_r, pygame.K_SPACE): self.reset_run(self.boss_rush); self.state = 'PLAYING'
                        elif e.key == pygame.K_ESCAPE: self.state = 'MENU'
            if self.state == 'PLAYING': self.update_play(dt)
            self.draw_play()
            if self.state == 'MENU':
                ov = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA); ov.fill((10, 14, 28, 165)); self.screen.blit(ov, (0, 0))
                t1 = self.f_title.render('NEON DROP: RUSH 3D', True, (248, 250, 255)); self.screen.blit(t1, t1.get_rect(center=(WIDTH//2, 140)))
                sub = self.f_hud.render(f'BEST: {self.save.data["highscore"]}   |   COINS: {self.save.data["bank"]}   |   JET: {JETS[self.save.data["selected"]]["name"]}   |   NET: {self.net.status}', True, (255, 215, 40)); self.screen.blit(sub, sub.get_rect(center=(WIDTH//2, 210)))
                rs = self.save.data.get('run_save')
                save_lbl = f'RESUME SAVED MISSION (CH {rs["chapter"]+1} - PTS {rs["score"]})' if rs else 'RESUME SAVED MISSION (EMPTY)'
                opts = [save_lbl, '4-CHAPTER CAMPAIGN', 'BOSS RUSH MODE', 'ONLINE / LAN MULTIPLAYER', 'JET HANGAR & UPGRADES', f'START MAP: {CHAPTERS[self.start_map]["name"]}', f'DIFFICULTY: {["CADET", "ACE", "VETERAN"][self.save.data["diff"]]}', 'EXIT TO DESKTOP']
                for i, op in enumerate(opts):
                    col = ((255, 190, 90) if i == self.menu_idx else (120, 130, 150)) if (i == 0 and not rs) else ((0, 220, 255) if i == self.menu_idx else (248, 250, 255))
                    self.pill(WIDTH//2 - 290, 255 + i * 62, 620, 48, ('>  ' + op + '  <' if i == self.menu_idx else op), col)
            elif self.state == 'MULTI':
                ov = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA); ov.fill((10, 14, 28, 185)); self.screen.blit(ov, (0, 0))
                mt = self.f_title.render('ONLINE / LAN SQUADRON', True, (0, 220, 255)); self.screen.blit(mt, mt.get_rect(center=(WIDTH//2, 180)))
                st = self.f_lg.render(f'STATUS: {self.net.status}', True, (65, 245, 115) if self.net.connected else (255, 215, 40)); self.screen.blit(st, st.get_rect(center=(WIDTH//2, 280)))
                self.pill(WIDTH//2 - 310, 360, 620, 62, f'HOST IP:PORT TO JOIN:  {self.ip_input}_   (TYPE IP)', (248, 250, 255))
                self.pill(WIDTH//2 - 310, 445, 620, 62, '[H] HOST LOBBY   |   [J] JOIN IP   |   [ENTER] LAUNCH FLIGHT', (0, 220, 255))
                hp = self.f_sm.render('Share your IPv4 (or Playit.gg / Radmin VPN IP) for online co-op!   |   ESC: Back', True, (180, 195, 215)); self.screen.blit(hp, hp.get_rect(center=(WIDTH//2, 560)))
            elif self.state == 'HANGAR':
                ov = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA); ov.fill((10, 14, 28, 195)); self.screen.blit(ov, (0, 0))
                j = JETS[self.hangar_idx]; owned = self.hangar_idx in self.save.data['unlocked']; eq = self.hangar_idx == self.save.data['selected']
                ht = self.f_title.render('AIRCRAFT HANGAR', True, (0, 220, 255)); self.screen.blit(ht, ht.get_rect(center=(WIDTH//2, 130)))
                t_rot = pygame.time.get_ticks() * 0.0022
                draw_jet_mesh(self.screen, math.sin(t_rot)*40, -15 + math.cos(t_rot)*12, 230.0, math.sin(t_rot)*0.45, -0.18, j, 0.0, 0.0)
                jn = self.f_lg.render(f'<   {j["name"]}   >', True, (248, 250, 255)); self.screen.blit(jn, jn.get_rect(center=(WIDTH//2, 540)))
                rl = self.f_hud.render(j['role'], True, j['trim']); self.screen.blit(rl, rl.get_rect(center=(WIDTH//2, 595)))
                js = self.f_hud.render(f'ARMOR: {j["hp"]}   |   TOP SPEED: {j["spd"]}   |   FIRE RATE: {int(1/j["fire"])}/s   |   BANK: {self.save.data["bank"]} COINS', True, (255, 215, 40)); self.screen.blit(js, js.get_rect(center=(WIDTH//2, 650)))
                st_lbl = 'EQUIPPED & READY' if eq else ('PRESS ENTER TO EQUIP' if owned else f'PRESS ENTER TO UNLOCK ({j["cost"]} COINS)')
                self.pill(WIDTH//2 - 280, 710, 560, 64, st_lbl, (65, 245, 115) if owned else (255, 155, 30))
                hp = self.f_sm.render(f'LEFT/RIGHT: Browse {len(JETS)} Aircraft   |   ENTER: Unlock/Equip   |   ESC: Back to Menu', True, (180, 195, 215)); self.screen.blit(hp, hp.get_rect(center=(WIDTH//2, 820)))
            elif self.state == 'PAUSED':
                ov = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA); ov.fill((10, 14, 28, 175)); self.screen.blit(ov, (0, 0))
                pt1 = self.f_title.render('GAME PAUSED', True, (0, 220, 255)); self.screen.blit(pt1, pt1.get_rect(center=(WIDTH//2, HEIGHT//2 - 50)))
                pt2 = self.f_hud.render('ESC / P: Resume   |   S: Save & Quit to Menu   |   M: Quit Without Saving', True, (248, 250, 255)); self.screen.blit(pt2, pt2.get_rect(center=(WIDTH//2, HEIGHT//2 + 40)))
            elif self.state == 'GAME_OVER':
                ov = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA); ov.fill((10, 14, 28, 185)); self.screen.blit(ov, (0, 0))
                gt1 = self.f_title.render('MISSION FAILED', True, (255, 55, 75)); self.screen.blit(gt1, gt1.get_rect(center=(WIDTH//2, HEIGHT//2 - 90)))
                gt2 = self.f_lg.render(f'Score: {self.score}   |   Coins Earned: +{self.run_coins}', True, (248, 250, 255)); self.screen.blit(gt2, gt2.get_rect(center=(WIDTH//2, HEIGHT//2)))
                gt3 = self.f_hud.render('R / SPACE: Retry Mission   |   ESC: Main Menu', True, (0, 220, 255)); self.screen.blit(gt3, gt3.get_rect(center=(WIDTH//2, HEIGHT//2 + 80)))
            pygame.display.flip()
        self.net.close(); pygame.quit()

if __name__ == '__main__':
    OnlineRushGame().run()
