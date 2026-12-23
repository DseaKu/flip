# Roadmap

This file describes the plan for flip. It records the phases, the decisions and
the open items.

## Goal

flip is a Bluetooth LE gamepad case for the Samsung Galaxy Z Flip 5. flip also
makes the smart-ci backbone better: each requirement of flip becomes a general
feature in smart-ci.

## Decisions

| Nr. | Decision                                       | Reason                                                                   |
| --- | ---------------------------------------------- | ------------------------------------------------------------------------ |
| 1   | New repo, not a fork of smart-ci               | GitHub does not fork a repo into the same account. No sensor history.    |
| 2   | West `import` of smart-ci, not a git submodule | smart-ci already uses west. One Zephyr pin for both projects.            |
| 3   | BLE HID (HID over GATT, "HOGP")                | The ESP32-C3 has BLE 5 only and no USB HID (USB-Serial-JTAG only).       |
| 4   | Inputs from the Zephyr input subsystem         | `gpio-keys` and `analog-axis`: debounce, deadzone, calibration in the devicetree. |
| 5   | Own battery                                    | The phone USB-C port stays free.                                         |

## Hardware plan (ESP32-C3 SuperMini)

| Function           | Pin                            | Note                                                 |
| ------------------ | ------------------------------ | ---------------------------------------------------- |
| Left stick X / Y   | GPIO0 / GPIO1 (ADC1 CH0 / CH1) |                                                      |
| Right stick X / Y  | GPIO3 / GPIO4 (ADC1 CH3 / CH4) |                                                      |
| Switches           | GPIO5, 6, 7, 10, 20, 21        | Stick clicks included. Use the internal pull-ups.    |
| Switches (reserve) | GPIO8, GPIO9                   | Strapping pins. Must not be low at boot.             |
| Do not use         | GPIO2                          | Strapping pin. A centered stick gives an undefined level at boot. |
| Do not use         | ADC2                           | Hardware erratum on the ESP32-C3.                    |

Power: LiPo cell, charger board with protection, power switch. Check the
dropout of the SuperMini regulator at a low cell voltage.

## Phases

### Phase 0 – Workspace and pipeline

- [x] `west.yml` imports smart-ci (`import: true`).
- [x] Minimal application: boot message with firmware version.
- [x] Temporary GitHub Actions pipeline: build for `esp32c3` and
      `native_sim`, smoke test on `native_sim`.
- [ ] First green pipeline run.
- [ ] Replace the temporary pipeline with the reusable smart-ci workflow
      (smart-ci tasks 1–3).

### Phase 1 – Inputs

- [ ] `gpio-keys` for all switches in `boards/esp32c3_supermini.overlay`.
- [ ] `analog-axis` for the 4 stick axes (ADC1).
- [ ] The serial console prints each input event.
- [ ] Calibration values for each stick.

### Phase 2 – BLE HID gamepad

- [ ] smart-ci task 4: fetch the `hal_espressif` blobs.
- [ ] Start from `samples/bluetooth/peripheral_hids`. Use a gamepad report
      descriptor.
- [ ] Gamepad module without hardware dependency: input events to HID report.
- [ ] The Flip 5 pairs. A gamepad test app shows all inputs.

### Phase 3 – Automated tests

- [ ] ztest for the gamepad module on `native_sim`.
- [ ] `native_sim` with the ADC emulator (`zephyr,adc-emul`): CI tests the
      inputs without hardware.

### Phase 4 – Hardware

- [ ] Battery, charger, power switch.
- [ ] Wiring and case.
- [ ] Power consumption and BLE connection parameters.

### Phase 5 – Hardware-in-the-Loop (with smart-ci Phase 4)

- [ ] The HIL runner flashes the board.
- [ ] Python `bleak` connects over BLE and reads the HID reports.

## Backbone tasks in smart-ci

smart-ci is in mentor mode. Its owner writes these changes.

| Nr. | Change in smart-ci                                                      | Needed for |
| --- | ----------------------------------------------------------------------- | ---------- |
| 1   | `build.sh` and `ws_init.sh` take the application and the manifest repo as arguments | Phase 0 |
| 2   | Publish the build image to GHCR, pinned by digest                       | Phase 0    |
| 3   | Reusable workflow (`on: workflow_call`)                                 | Phase 0    |
| 4   | `west blobs fetch hal_espressif` in the workspace setup                 | Phase 2    |
| 5   | Release tags, so flip can pin a backbone version                        | Phase 2    |
| 6   | Move the sensor application to `samples/sensor/`                        | Later      |

## Open items

| Item                                              | Plan                                                       |
| ------------------------------------------------- | ---------------------------------------------------------- |
| Battery level needs an ADC pin. Only GPIO2 is free. | Check a divider on GPIO2 against the strapping levels, or skip the battery level. |
| `revision: main` in `west.yml` is not reproducible | Pin a smart-ci tag after smart-ci task 5.                 |
