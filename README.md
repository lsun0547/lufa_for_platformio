# LUFA for PlatformIO

This repository provides [LUFA (Lightweight USB Framework for AVRs)](https://github.com/abcminiuser/lufa) as a PlatformIO-compatible library.

The LUFA directory structure is preserved in its entirety, so all original documentation can still be generated through Doxygen. PlatformIO support is added through a `library.json` manifest and a Python build script that allows projects to specify which LUFA source files should be compiled. These two files are the only changes made to the library.

## Installation

Add the repository to your project's `platformio.ini`:

```ini
lib_deps =
    https://github.com/lsun0547/lufa_platformio.git
```

## Source filtering

By default, the library includes source files under the `LUFA/` directory and excludes standalone projects, demos, bootloaders, and build tests.

You can override the default source filter by adding `lufa_build_filter` to your `platformio.ini`.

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

See the original LUFA repository for licensing information.