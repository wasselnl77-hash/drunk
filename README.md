# Drunk

A launcher for [Sober](https://sober.vinegarhq.org), the way to play Roblox on Linux. It runs Roblox at a lower
resolution and stretches it over your whole screen, so a weak laptop gets more FPS.

![Drunk in use: the preview gets coarser with every resolution, the ball gets stretched, and Play zooms into it](docs/drunk.gif)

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
tar xf drunk-0.2-linux-x86_64.tar.gz
cd drunk-0.2
./install.sh
```

Drunk is in your app menu now. `./install.sh --remove` takes it away again.

## What it does

- Up to ten resolutions, from your screen's own down to 480 × 270
- **Shape:** stretched, black bars, or zoomed so it fills the screen and loses its edges
- **Picture:** smooth, sharp with FSR, or clean blocks of pixels. You choose how much FSR sharpens
- **FPS limit:** 60 or 30, for games that jump around. gamescope rounds it to what fits your screen
- **Power:** full processor power while Roblox runs, if your system has `powerprofilesctl`. The old power mode comes back
  by itself
- The preview gets as coarse and as wide as the game will be. The lower the resolution, the drunker the camera
- It closes when Roblox starts, so it takes nothing away from the game. Everything you chose is there again next time

| Key | |
|---|---|
| up, down | resolution |
| left, right | shape |
| F | picture |
| +, - | sharpness |
| L | FPS limit |
| P | power |
| M, or a click on the preview | hold the ball still |
| Enter | play |
| Esc | close |

`drunk-terminal` is the same thing for a terminal.

## How it is made

In [Coal](https://github.com/wasselnl77-hash/coal), my own language. There is no toolkit and no C library in it. Coal's
`window` module talks to the desktop over the Wayland socket and draws every dot. The program is about 280 KB and uses
2.6 MB of memory. The animation takes about 8% of one processor core on my laptop, and stops when you leave it alone.

| File | |
|---|---|
| `main.coal` | the window |
| `scene.coal` | the ball |
| `motion.coal` | the springs behind everything that moves |
| `launch.coal` | the resolutions, the options and the start of Sober |
| `terminal.coal` | the terminal version |

With Coal 0.4 or newer installed, `./build.sh` builds it.

## Good to know

- It was only tested on one laptop with KDE Plasma. If it doesn't work on yours, open an issue.
- Your screen's own resolution starts Sober without gamescope, unless you set an FPS limit.
- Close Sober before you change the resolution.
- Drunk doesn't change Roblox or Sober, it only starts them. It has nothing to do with Roblox Corporation or the makers of Sober.
- An AI wrote most of the code. I decided what it should be, and tested it by playing.

## License

MIT, see `LICENSE`. The letters come from Adwaita Sans, under the SIL Open Font License, see `docs/FONT-LICENSE.txt`.
