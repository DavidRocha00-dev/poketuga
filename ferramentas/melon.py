"""Emulador melonDS (o motor do Delta) sem janela, para ver o jogo como ele aparece no telemovel. Usa o nucleo libretro.
    from melon import Melon; m = Melon(rom, sav); m.espera(600); m.tecla('A'); m.foto('x.png')"""
import ctypes as C, os, sys
from PIL import Image
NUCLEO = '/home/claude/melonds/melonds_libretro.so'; SISTEMA = b'/home/claude/melon_sys'
ENV = C.CFUNCTYPE(C.c_bool, C.c_uint, C.c_void_p); VID = C.CFUNCTYPE(None, C.c_void_p, C.c_uint, C.c_uint, C.c_size_t)
AUD = C.CFUNCTYPE(None, C.c_int16, C.c_int16); AUB = C.CFUNCTYPE(C.c_size_t, C.c_void_p, C.c_size_t); POL = C.CFUNCTYPE(None); INP = C.CFUNCTYPE(C.c_int16, C.c_uint, C.c_uint, C.c_uint, C.c_uint)
class Info(C.Structure): _fields_ = [('path', C.c_char_p), ('data', C.c_void_p), ('size', C.c_size_t), ('meta', C.c_char_p)]
class Var(C.Structure): _fields_ = [('key', C.c_char_p), ('value', C.c_char_p)]
B = dict(B=0, Y=1, SEL=2, S=3, U=4, D=5, L=6, R=7, A=8, X=9)
OPC = {b'melonds_boot_directly': b'enabled', b'melonds_threaded_renderer': b'disabled', b'melonds_screen_layout': b'Top/Bottom', b'melonds_touch_mode': b'Touch', b'melonds_console_mode': b'DS', b'melonds_use_fw_settings': b'disable'}
class Melon:
    def __init__(s, rom, sram=None):
        s.l = l = C.CDLL(NUCLEO); s.on = set(); s.toque = None; s.quadro = None; s.pf = 0
        s.cb = [ENV(s._env), VID(s._vid), AUD(lambda a, b: None), AUB(lambda d, n: n), POL(lambda: None), INP(s._inp)]
        for n, c in zip(('environment', 'video_refresh', 'audio_sample', 'audio_sample_batch', 'input_poll', 'input_state'), s.cb): getattr(l, 'retro_set_' + n)(c)
        l.retro_init(); s.buf = open(rom, 'rb').read(); s.cb2 = C.c_char_p(s.buf)
        assert l.retro_load_game(C.byref(Info(rom.encode(), C.cast(s.cb2, C.c_void_p), len(s.buf), None))), 'o nucleo nao abriu o jogo'
        l.retro_get_memory_data.restype = C.c_void_p; l.retro_get_memory_size.restype = C.c_size_t; l.retro_serialize_size.restype = C.c_size_t
    def _env(s, cmd, data):
        cmd &= 0xFFFF
        if cmd == 10: s.pf = C.cast(data, C.POINTER(C.c_int))[0]; return True
        if cmd in (9, 31, 30): C.cast(data, C.POINTER(C.c_char_p))[0] = SISTEMA; return True
        if cmd == 15:
            v = C.cast(data, C.POINTER(Var))[0]; o = OPC.get(v.key)
            if o is None: return False
            C.cast(data, C.POINTER(Var))[0].value = o; return True
        if cmd == 17: C.cast(data, C.POINTER(C.c_bool))[0] = False; return True
        return False
    def _vid(s, d, w, h, p):
        if d: s.quadro = (C.string_at(d, p * h), w, h, p)
    def _inp(s, port, dev, idx, i):
        if dev == 1: return 1 if i in s.on else 0
        if dev == 6 and s.toque:
            if i == 2: return 1
            x, y = s.toque; return int((x * 2 / 256 - 1) * 32767) if i == 0 else int(((y + 192) * 2 / 384 - 1) * 32767)
        return 0
    def espera(s, n):
        for _ in range(n): s.l.retro_run()
    def tecla(s, k, dura=10, depois=14): s.on.add(B[k]); s.espera(dura); s.on.discard(B[k]); s.espera(depois)
    def martela(s, k, n, cada=34):
        for _ in range(n): s.tecla(k, 6, cada - 6)
    def toca(s, x, y): s.toque = (x, y); s.espera(8); s.toque = None; s.espera(30)
    def foto(s, f, inteira=False):
        d, w, h, p = s.quadro; i = Image.frombuffer('RGB', (w, h), d, 'raw', 'BGRX' if s.pf == 1 else 'BGR;16', p, 1)
        os.makedirs(os.path.dirname(os.path.abspath(f)), exist_ok=True); (i if inteira else i.crop((0, 0, 256, 192))).save(f)
    def guardar(s, f):
        n = s.l.retro_serialize_size(); b = C.create_string_buffer(n); assert s.l.retro_serialize(b, C.c_size_t(n)); open(f, 'wb').write(b.raw)
    def abrir(s, f): b = open(f, 'rb').read(); assert s.l.retro_unserialize(b, C.c_size_t(len(b)))
    def por_gravacao(s, f):
        d = open(f, 'rb').read(); n = s.l.retro_get_memory_size(0); p = s.l.retro_get_memory_data(0); C.memmove(p, d, min(n, len(d))); return n
