# UPnP Renderer plugin for Lyrion Music Server

> **AI disclosure:** this plugin was written with the assistance of an AI system (Claude, by Anthropic) and
> tested by a human on real hardware. It is open source (MIT). It has not been independently audited; use at your own risk.

Shows every connected Lyrion (LMS) player as a **UPnP/DLNA renderer**, so UPnP controllers such as Samsung Music
(Smart View), Hi-Fi Cast or BubbleUPnP can play to it. Playback is done by LMS itself, so there is **no queue limit**,
**seeking is handled by LMS**, and live state events keep the controller's seek bar and play/pause button in sync.

- Pure Perl plugin: no extra software, no Docker needed. One renderer per player, added/removed automatically.
- Tested with **Samsung Music, Hi-Fi Cast and BubbleUPnP** on a piCorePlayer (Squeezelite).
- Not the same as philippe44's *UPnP/DLNA Bridge*, which does the opposite (LMS plays to UPnP devices).

## Install (from inside LMS)
1. Open the LMS web interface, **Settings > Plugins**.
2. Scroll to the bottom, **Additional Repositories**, and add this address:

       https://raw.githubusercontent.com/sdbabhishek/lms-upnp-renderer-repo/main/repo.xml

3. Click **Apply**. The page reloads and a new section lists **UPnP Renderer**.
4. Tick **UPnP Renderer**, click **Apply**, and **restart LMS** when asked
   (Docker: `docker restart <your LMS container>`).
5. In your UPnP controller (for example Samsung Music > Smart View), look for **"<player name> (LMS UPnP)"**.

Do not just copy the plugin folder into `cache/InstalledPlugins/Plugins`: LMS removes plugin folders it did not install itself.

### Requirements
- Lyrion / Logitech Media Server 8.0 or newer.
- Phone/PC and the LMS server on the same network. UDP 1900 (SSDP) and TCP 49494 (changeable) must be free.
- **Docker:** run LMS with host networking (UPnP discovery uses multicast).
- The built-in **UPnP/DLNA Media Interface** plugin also publishes a renderer with the same player name. Some controllers
  (Samsung Smart View) then show only one of them. Disable that plugin if "(LMS UPnP)" does not appear.

### Update / uninstall
- Update: Settings > Plugins shows an available update; apply and restart LMS.
- Uninstall: untick **UPnP Renderer**, apply, restart LMS.

## Settings
Settings > Plugins > **UPnP Renderer**: name format (`{name} (LMS UPnP)`), players to hide, HTTP port (default 49494).
Restart LMS after changing the name format or the port.

## Known limitations
- **Windows "Cast to device" does not work** (Windows finds the renderer, reads its description, then stops without
  sending a track; the cause is unknown).
- VLC cannot cast to UPnP renderers (Chromecast only). OpenHome-only controllers (e.g. Linn Kazoo) are not supported.
- Repeat/shuffle set from the controller are ignored. Gapless needs the controller to send the next track in advance.
- Seeking in remote streams needs the source server to support HTTP range requests.
- Virtual players made by the UPnP bridge plugin (fake MAC `bb:bb:...`) are not republished.
- Other controllers are untested; reports are welcome.

## Troubleshooting
1. Is the plugin enabled and LMS restarted? (Settings > Plugins)
2. Phone and server on the same network (no guest Wi-Fi / AP isolation)?
3. Close and reopen the controller app, then wait about 10 seconds for the list to fill.
4. Switch on debug logging (no restart needed; resets when LMS restarts):

       python3 - <<'PY'
       import urllib.request, json
       d=json.dumps({"id":1,"method":"slim.request","params":["",["debug","plugin.upnprenderer","DEBUG"]]}).encode()
       urllib.request.urlopen(urllib.request.Request("http://LMS_IP:9000/jsonrpc.js",d,{"Content-Type":"application/json"}))
       PY

   The LMS `server.log` then shows each request (`SOAP ...`) and event delivery (`NOTIFY ...`).
5. Open an issue on GitHub and include the relevant log lines and the controller you use.

## This repository
| Path | Content |
|---|---|
| `UPnPRenderer/` | the plugin (Perl) |
| `repo.xml` | repository file LMS reads (version, download URL, checksum) |
| `build.py` | builds the release zip and updates `repo.xml` |
| `standalone-python/` | earlier standalone Python version (alternative, not maintained) |
| `docs/PUBLISHING.md` | release checklist |

To release a new version: change `<version>` in `UPnPRenderer/install.xml`, run `python3 build.py`, commit,
and attach the new zip to a GitHub release tagged `vX.Y.Z`.

MIT licensed. Copyright (c) 2026 Abhishek.
