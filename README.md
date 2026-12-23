# flip

A Bluetooth LE gamepad for the Samsung Galaxy Z Flip 5.
Hardware: ESP32-C3 SuperMini, 2 analog sticks, switches, own battery.
Firmware: Zephyr.

The build backbone is [smart-ci](https://github.com/DseaKu/smart-ci).
flip imports smart-ci with west. flip uses the same Zephyr version, build image and pipeline.
flip is the second consumer of smart-ci, so it makes the backbone better.

Status: Phase 0 (workspace and pipeline).

## Workspace

```
flip-gaming-case/        west workspace (not a git repo)
├── flip/                this repo: west manifest + application
├── smart-ci/            build backbone (west project)
├── zephyr/
└── modules/hal/espressif/
```

Set up the workspace (in the smart-ci build image, or with a local `west`):

```sh
west init -l flip
west update --narrow -o=--depth=1
```

To work on smart-ci and flip together: make a branch in `smart-ci/`.
`west update -k` keeps your branch checked out.

## Documentation

- [Roadmap](docs/roadmap.md): phases, hardware plan, open items
