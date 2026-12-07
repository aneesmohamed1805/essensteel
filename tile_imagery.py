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
    return OVERRIDES.get(key, 'tiles/' + key + ('-v2' if key == 'app-manufacturing' else '-v1'))

def tile_alt(key):
    return ALTS[key]

OVERRIDES = {
 'as-wire':'tiles/app-power-v1','cable-armouring':'company/production-v1','submarine-armouring':'company/stock-v1',
 'pc':'polish/bridge-pc-v1', 'app-infra':'polish/bridge-infra-v1',
 'acsr':'sliders/power-v1', 'galv':'sliders/other-v1',
 'duct':'sliders/telecommunications-v1', 'special':'tiles/app-manufacturing-v2',
 'app-construction':'sliders/construction-v1',
 'app-power':'tiles/app-power-v1', 'app-telecommunications':'tiles/app-telecommunications-v1',
}
ALTS.update({
 'as-wire':'Overhead power-line infrastructure and conductors',
 'cable-armouring':'Steel wire coils on take-up stations inside Essen Steel',
 'submarine-armouring':'Steel wire stock coils within Essen Steel’s factory',
 'pc':'Curved concrete access bridges in a Dubai urban setting with late-afternoon light',
 'app-infra':'Sweeping elevated concrete ramp at a Dubai highway interchange in warm sunlight',
 'acsr':'Overhead transmission towers and conductors in evening light',
 'galv':'Galvanised chain-link fencing beside a date palm plantation',
 'duct':'Cable ducts laid along an urban installation route',
 'special':'Finished nails and wire forms in a downstream manufacturing workshop',
 'app-construction':'Completed high-rise buildings with vertical facade fins in Dubai',
})
