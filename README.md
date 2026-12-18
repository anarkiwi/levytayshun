# levytayshun

The C64 host of [deity-informant](https://github.com/anarkiwi/deity-informant)'s 6502
lifter over [vagrant-moses](https://github.com/anarkiwi/vagrant-moses)' machine: the C64
device model, machine description, cycle-exact oracle, call and frame checks, SMC
scenarios, and the C64 layer of the 6502 → C translation.

## Install

```bash
pip install levytayshun
pip install -e ".[dev]"     # tests, tools, lint
```

## Use

```python
from levytayshun import host
from levytayshun.cgen import translate_c64

c, h, info = translate_c64(image, init, play, loaded=(lo, hi), header="tune.h")
```

```bash
levytayshun-cgen player.bin --load 0x1000 --init 0x1000 --play 0x1003 -o tune.c
pytest                      # tests, -m "not roms" by default
docker build -f docker/Dockerfile --target test -t levytayshun:test . && docker run --rm levytayshun:test
```

## Docs

- [The C64 host of the lifter: devices, machine description, oracle, checks, scenarios, tools](docs/lift.md)
- [C64 programs as C: the I/O model and host](docs/cgen.md)
- [Layering](docs/layering.md)
