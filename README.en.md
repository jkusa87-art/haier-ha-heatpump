# haier-ha-heatpump

<p align="center"><img src="docs/img/baner-facebook.png" alt="Haier heat pump in Home Assistant" width="720"></p>

🇵🇱 [Polski](README.md) | 🇬🇧 **English**

Control and monitor a **Haier** heat pump from **Home Assistant**, with no cloud and without replacing the controller.

Home Assistant integration for a Haier monoblock air-to-water heat pump (**AU082FYCRA(HW)**, wired controller **YR-E27**, hydraulic module **ATW-A01**). An ESP32 with an RS485 transceiver running ESPHome sits on the controller bus, reads the pump's Modbus registers and can write setpoints. On top of that: a weather-compensated heating curve, automatic ECO/QUIET/TURBO mode selection, per-zone underfloor heating control with Shelly Gen4 relays, and COP and heat estimation.

> ⚠️ **Warning.** Writing to the pump's bus can misconfigure the unit or void the warranty. The project is provided "as is", at your own risk. Start with read-only access and enable writing only when you understand what each function does.

> 🚀 **New to this?** Start with the step-by-step guide: **[`docs/start-here.en.md`](docs/start-here.en.md)**. It explains in plain language what to buy, how to wire it and in which order to bring it up.

> 📝 Most documentation (guides, register notes) is written in **Polish**. Register tables, code and YAML are language-neutral. The English files are marked `.en.md`.

## What is this

The Haier pump has a wired controller (YR-E27) but **no weather-compensated heating curve**: the flow temperature is set by hand on the controller. This project:

1. connects an **ESP32 + RS485 module** to the Modbus bus between the controller and the pump (the ESP listens passively and sends writes only in a quiet gap on the bus),
2. reads temperatures, compressor frequency, operating mode, errors and more from the Modbus RTU registers,
3. lets you change the heating (CO) and domestic hot water (CWU) setpoints and the ECO/QUIET/TURBO mode from Home Assistant,
4. implements a **heating curve** in Home Assistant driven by the outdoor temperature,
5. selects the operating mode automatically (ECO / QUIET / TURBO),
6. controls **underfloor heating zones** through Shelly Gen4 relays,
7. calculates **COP** and estimates the heat delivered to the floor loops.

## Who it is for

People with a Haier AU…FYCRA / ATW-A01 pump (or a related one) who want to integrate it with Home Assistant and know the basics of ESPHome. The project was built and tested on a **Haier AU082FYCRA(HW)** with a YR-E27 controller and an ATW-A01 module. Other models may use different addresses and function codes. See [`docs/compatibility.md`](docs/compatibility.md) for what was verified in practice and what comes only from documentation.

## Contents

| Folder | What you will find |
|---|---|
| [`hardware/`](hardware/README.md) | Parts list, wiring, mounting notes |
| [`protocol/`](protocol/modbus-registers.md) | Modbus RTU register map, frame description and write method, controller menu function codes (appendix) |
| [`esphome/`](esphome/README.md) | Full ESPHome config `haier-pompa.yaml` (uses `!secret`, no home data) |
| [`homeassistant/`](homeassistant/README.md) | Ready-made YAML packages (curve, modes, zones, COP), entity list and logic |
| [`docs/`](docs/start-here.en.md) | **Beginner's guide**, model compatibility, lessons learned, privacy checklist |

## Architecture in short

```
 controller YR-E27  ◄──── RS485 ────►  ATW-A01 module / unit
        ▲                                   ▲
        └────────── ESP32 + RS485 ──────────┘   (read, optionally write)
                         │ Wi-Fi
                         ▼
                 Home Assistant (ESPHome)
                         │
        ┌────────────────┼──────────────────┐
        ▼                ▼                  ▼
  heating curve     ECO/QUIET/TURBO     underfloor zones
  (outdoor temp.)   modes (AUTO)        (Shelly Gen4, BLE sensors)
```

## Similar projects

This project was inspired by other work on Haier pumps. Have a look at them too: **PyHaier**, **haier-modbus**, **HaierPi**. The register map and the principle of building write frames come from PyHaier (GPL). What is different here: native ESPHome + Home Assistant, a heating curve in HA, zone control and COP reporting.

## Credits and origin

This project builds on the work of others and says so clearly:

- **PyHaier** (github.com/ktostam/PyHaier, GPL): the pump's **Modbus register map** and the **principle of building write frames** (SetCHTemp / SetDHWTemp) come from this project. It did the hard reverse-engineering of the registers. Without it this project would not exist.
- Documentation of the YR-E27 controller (manufacturer): the source of the menu function-code table, rewritten here in a different layout.
- Other projects worth a look: **haier-modbus**, **HaierPi**.

**What is new in this repository (the author's work):**

- an ESPHome implementation: a frame parser on the ESP32 (synchronisation, CRC check, pairing requests with responses), writes in a quiet gap on the bus with retries and read-back confirmation, a watchdog,
- Home Assistant integration (entities, setpoint ranges, register dump),
- the heating curve in HA, automatic ECO/QUIET/TURBO mode, underfloor zone control, COP and heat estimation,
- verification on the AU082FYCRA(HW) with a YR-E27 controller, and lessons from testing.

## License

The whole repository: **GNU GPL v3.0** (see `LICENSE`), consistent with PyHaier's license, from which the register map comes. The manufacturer's original PDFs are not in the repository.
