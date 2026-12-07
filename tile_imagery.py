"""Campaign-led tile assets, separate from authentic product/evidence photography."""

ALTS = {
    'pc': 'Prestressing strand stock beside a concrete road viaduct in golden-hour light',
    'pc-wire': 'Close detail of smooth prestressing wire coils and their packing straps',
    'acsr': 'Steel core wire and strand with an overhead transmission corridor beyond',
    'as-wire': 'Reflective metallic wire with overhead line infrastructure in the distance',
    'cable-armouring': 'Galvanised wire with finished cable reels in a production setting',
    'submarine-armouring': 'Steel armouring wire with a cable-laying vessel in a harbour',
    'galv': 'Galvanised wire and a chain-link fence alongside planted land',
    'cold-drawn': 'Packed cold drawn wire with green straps and its stock identifier',
    'spring': 'A finished quilted mattress in a naturally lit bedroom',
    'duct': 'Fine draw wire beside cable-installation ducts',
    'special': 'Wire take-up equipment and a packed wire coil',
    'app-infra': 'A concrete road flyover with warm sunlight across its deck and piers',
    'app-construction': 'Concrete floor beams and columns on a building construction site',
    'app-power': 'Overhead transmission towers and conductors across an open landscape',
    'app-telecommunications': 'Orange cable ducts along an organised urban installation route',
    'app-other': 'Tomato plants supported by fine trellis wires inside a greenhouse',
    'app-manufacturing': 'Finished nails and wire forms in a downstream manufacturing workshop',
    'app-bedding': 'An inviting finished bed with warm lighting and textured linen',
}

def tile_asset(key):
    return 'tiles/' + key + ('-v2' if key == 'app-manufacturing' else '-v1')

def tile_alt(key):
    return ALTS[key]
