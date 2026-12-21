# LUFA for PlatformIO

This repository provides [LUFA (Lightweight USB Framework for AVRs)](https://github.com/abcminiuser/lufa) as a PlatformIO-compatible library.

The LUFA directory structure is preserved in its entirety, so all original documentation can still be generated through Doxygen. PlatformIO support is added through a `library.json` manifest and a Python build script that allows projects to specify which LUFA source files should be compiled. These are the only additions to the original LUFA repository; all upstream source files and directory structure remain unchanged.

## Installation

Add the repository to your project's `platformio.ini`:

```ini
lib_deps =
    https://github.com/lsun0547/lufa_platformio.git
```

## Source filtering

The `lufa_build_filter` option is implemented by the library's custom build script. It overrides the default source selection and allows projects to compile only the LUFA components they require.

By default, the library includes files under `LUFA/Common/`, `LUFA/Drivers/`, and `LUFA/Platform/`. Standalone projects, demos, bootloaders, and build tests are excluded.

You can override the default source filter by adding `lufa_build_filter` to your `platformio.ini`. The option accepts PlatformIO source filter syntax.

Here is an example for an HID mouse running on an ATmega16U2 using LUFA:

```ini
lufa_build_filter =
    -<*>
    +<Demos/Device/ClassDriver/Mouse/Descriptors.c>
    +<Demos/Device/ClassDriver/Mouse/Descriptors.h>
    +<LUFA/Drivers/USB/Core/*.c>
    +<LUFA/Drivers/USB/Core/AVR8/*.c>
    +<LUFA/Drivers/USB/Class/Device/HIDClassDevice.c>
    +<LUFA/Drivers/USB/Class/Common/*.c>
```

The filter uses PlatformIO's standard source filter syntax. Paths are relative to the library root.

Multiple directories and individual source files can be included or excluded as needed.

If no custom filter is specified, the default filter is used.

## License

This package retains the original LUFA library and its licensing terms.

LUFA is Copyright (C) Dean Camera, 2021.

The original LUFA license, including its permission notice and warranty disclaimer, is provided in [`LUFA/license.txt`](LUFA/license.txt).

The PlatformIO integration files (`library.json`, `lufa_build_filter.py`) are additions to the original LUFA repository and are distributed under the same licensing terms.