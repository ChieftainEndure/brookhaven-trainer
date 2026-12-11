"""Named sample presets. Values are examples for the write-up."""

PRESETS = {
    'Role List': 'Preset Role List on the Brookhaven page.',
    'Avatar Items': 'Avatar Items for Brookhaven.',
    'House Tools': 'Brookhaven entry called House Tools.',
}


def names():
    return list(PRESETS)


def get(name):
    return PRESETS[name]
# ru5u-0e4b
