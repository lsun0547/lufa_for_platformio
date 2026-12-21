Import("env")

if env.IsIntegrationDump():
    Return()

global_env = DefaultEnvironment()

# read custom filter
raw_filter = global_env.GetProjectOption(
    "lufa_build_filter",  # platformio.ini variable name
    default=""
)

filters = [
    line.strip()
    for line in raw_filter.splitlines()
    if line.strip()
]

if filters:
    env.Replace(SRC_FILTER=filters)

    print("LUFA: Using custom source filter:")
    for item in filters:
        print("  " + item)
else:
    # default: include the LUFA drivers, common headers, platform-specific code, and nothing else
    env.Replace(SRC_FILTER=[
        "-<*>",
        "+<LUFA/Common/**>",
        "+<LUFA/Drivers/**>",
        "+<LUFA/Platform/**>"
    ])

    print("LUFA: Using default source filter.")
