# Drunk

A launcher for [Sober](https://sober.vinegarhq.org), the way to play Roblox on Linux. It runs Roblox at a lower
resolution and stretches it over your whole screen, so a weak laptop gets more FPS.

![The Drunk window at 960 × 540: seven resolutions, a preview, and a Play button](docs/drunk.png)

## Does it help?

> On graphics 2, my flashlight in the Backrooms didn't even work. Now I play it on 10, at 59 FPS.

It does when your graphics chip is what's slow. On my laptop (Ryzen 5 7520U, Radeon 610M, 7 GB of memory), at 960 × 540:

| Game | Graphics level | FPS |
|---|---|---|
| a Backrooms game | 10 | 59, with the graphics chip at 100% |
| Entrenched | 10 | 50 to 60 |
| Entrenched | 2 | 80 |

At 1920 × 1080 on graphics 10, most games gave me 20 to 30. I haven't measured these two at both resolutions yet.
When the processor is what's slow, in big battles for example, a lower resolution changes much less.

## Install

You need Sober from Flathub, and a Wayland desktop. The stretching is done by gamescope, as a Flatpak extension:

```
flatpak install flathub org.vinegarhq.Sober
flatpak install flathub org.freedesktop.Platform.VulkanLayer.gamescope
```

If Flatpak asks for a version of gamescope, take the newest one.

Then get the [newest release](https://github.com/wasselnl77-hash/drunk/releases/latest), and:

```
tar xf drunk-0.1-linux-x86_64.tar.gz
cd drunk-0.1
./install.sh
```

Drunk is in your app menu now. `./install.sh --remove` takes it away again.

## What it does

- Seven resolutions, from 1920 × 1080 down to 640 × 480
- Stretched, or black bars, when the shape is not the one of your screen
- Smooth, or sharp with FSR
- The preview gets as coarse and as wide as the game will be
- Full processor power while Roblox runs, if your system has `powerprofilesctl`. The old power mode comes back by itself
- It closes when Roblox starts, so it takes nothing away from the game

| Key | |
|---|---|
| up, down | resolution |
| left, right | stretched or black bars |
| F | smooth or sharp |
| Enter | play |
| Esc | close |

`drunk-terminal` is the same thing for a terminal.

![1024 × 768 or 800 × 600 stretched: the ball in the preview gets wide](docs/stretched.png)

## How it is made

In [Coal](https://github.com/wasselnl77-hash/coal), my own language. There is no toolkit and no C library in it. It talks to
the desktop over the Wayland socket and draws every dot itself. The program is about 90 KB and uses 1.9 MB of memory.

| File | |
|---|---|
| `main.coal` | the window |
| `wayland.coal` | windows, mouse and keyboard for any Coal program |
| `launch.coal` | the resolutions and the start of Sober |
| `terminal.coal` | the terminal version |
| `font.coal` | the letters, made by `tools/make_font.py` |

With Coal installed, `./build.sh` builds it.

## Good to know

- It was only tested on one laptop with KDE Plasma. If it doesn't work on yours, open an issue.
- The 1920 × 1080 entry starts Sober without gamescope when that is your screen's own resolution.
- Close Sober before you change the resolution.
- Drunk doesn't change Roblox or Sober, it only starts them. It has nothing to do with Roblox Corporation or the makers of Sober.
- An AI wrote most of the code. I decided what it should be, and tested it by playing.

## License

MIT, see `LICENSE`. The letters come from Adwaita Sans, under the SIL Open Font License, see `docs/FONT-LICENSE.txt`.
