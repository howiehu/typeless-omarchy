"""Audited Typeless 2.5.0 x86_64 patch profile; no vendor modules included."""
MAIN = 'dist/main/index.js'
EXPECTED = {MAIN: 'c9771c87bd5d0eeb41aaafeda9c4092d018ce100cd543aae6f0b7a9826612f35'}
AUTOSTART_ANCHOR = "sh=_0x215f94=>'env\\x20'+Oa+_0x497166(0x2ce)+_0x215f94+"
DESKTOP_ANCHOR = '_0x4c9568[_0x8bd114(0x57f)](_0x4e7bf5),Ky(_0x484d25);'
HUD_ANCHOR = 'uc=(_0x5ca64d,_0x1259af)=>{const _0x16f861=_0x497166;'
UPDATER_ANCHOR = '[_0x497166(0x227)](){const _0x2ca4db=_0x497166;'


def patch_main(archive, common):
    raw = archive.read(MAIN)
    if common['sha'](raw) != EXPECTED[MAIN]:
        raise ValueError('Unsupported Typeless 2.5.0 build: ' + MAIN)

    def once(source, anchor, replacement):
        if source.count(anchor) != 1:
            raise ValueError('Typeless 2.5.0 patch anchor changed: ' + anchor[:55])
        return source.replace(anchor, replacement)

    main = raw.decode()
    main = once(main, AUTOSTART_ANCHOR, AUTOSTART_ANCHOR.replace(
        '+_0x215f94+', '+typelessOmarchyAutostartExecutable(_0x215f94)+'))
    main = once(main, DESKTOP_ANCHOR,
                'if(!typelessOmarchyManagedDesktop(_0x484d25)){' + DESKTOP_ANCHOR + '}')
    main = once(main, HUD_ANCHOR, HUD_ANCHOR + 'typelessOmarchyHudState(_0x5ca64d,_0x1259af);')
    updater = common['UPDATER_HOOK'][len(common['UPDATER_ANCHOR']):]
    updater = updater.replace('_0x11c115', '_0x44c55d').replace('updater:we', 'updater:Pe').replace('_0x375e04', '_0x294d9e')
    main = once(main, UPDATER_ANCHOR, UPDATER_ANCHOR + updater)
    policy = (common['UPDATER_POLICY'].replace('_0x375e04', '_0x294d9e')
              .replace('_0x47aeda', '_0x4cf96a')
              .replace('2.2.0 and 2.2.1', '2.2.0, 2.2.1 and 2.5.0')
              .replace('2.2.0 和 2.2.1', '2.2.0、2.2.1 和 2.5.0'))
    hud = common['HUD_STATE'].replace('og(positions)', 'zm(positions)')
    preflight = common['MAIN_HOOK'].replace('_0x11c115', '_0x44c55d')
    return (common['AUTOSTART_ROUTER'] + common['DESKTOP_GUARD'] + hud + policy + main + preflight).encode()


def patch(archive, common):
    renderer = common['load_profile']('renderer250')
    return {MAIN: patch_main(archive, common), **renderer.patch(archive, common)}
