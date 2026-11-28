"""Guarded renderer substitutions for Typeless 2.5.0 x86_64."""
ENTRY = 'dist/renderer/static/js/BR66m9vB.mjs'
SETTINGS = 'dist/renderer/static/js/KHNF06CX.mjs'
EXPECTED = {
    ENTRY: '4ff8e1720b81863d7cdc7e81a8206359f3512d3c51f5a668b5141282ac3ababe',
    SETTINGS: 'b25c4a8f641454e6d876f84f02c146939e80a2f94317a47b8ed43d820bd78d76',
}
RESULT_ANCHOR = 'if(!_0x5b106c)return;const [_0x5f427b,_0x27b0c1]=await fr()'
RESULT_HOOK = """if(!_0x5b106c)return;
if(!await window.ipcRenderer.invoke('typeless-omarchy:has-input')){
  await _0x27caf6(_0x54f13c.userPrompt??'',_0x23586e,_0x54f13c.webMetadata||{},_0x32fe6e);
  return;
}
const [_0x5f427b,_0x27b0c1]=await fr()"""
SETTINGS_ANCHOR = "const _0x59a8fa=await window['ipcRenderer']['invoke']('updater:check-for-update');"
SETTINGS_HOOK = SETTINGS_ANCHOR + """if(_0x59a8fa?.managedByPackageManager){
  _0x40a2fe();await window.ipcRenderer.invoke('typeless-omarchy:show-update-policy');return;
}"""


def patch(archive, common):
    sources = {name: archive.read(name) for name in EXPECTED}
    for name, digest in EXPECTED.items():
        if common['sha'](sources[name]) != digest:
            raise ValueError('Unsupported Typeless 2.5.0 renderer: ' + name)

    def once(name, anchor, replacement):
        source = sources[name].decode()
        if source.count(anchor) != 1:
            raise ValueError('Typeless 2.5.0 renderer patch anchor changed: ' + name)
        return source.replace(anchor, replacement).encode()

    return {
        ENTRY: once(ENTRY, RESULT_ANCHOR, RESULT_HOOK),
        SETTINGS: once(SETTINGS, SETTINGS_ANCHOR, SETTINGS_HOOK),
    }
