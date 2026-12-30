# OpenFS

An original flight simulator written in Rust, started from its own launcher. It
contains no code or assets of Microsoft Flight Simulator. If you have Flight Simulator
2004 (FS9) or Flight Simulator X (FSX) installed, the game reads its terrain, sky,
airports, aircraft and sounds from there while it runs. None of it comes with OpenFS,
and nothing in those folders is changed. Without either, you can fly over satellite
imagery from the internet, or over a real-world landscape that comes with OpenFS and needs
no internet.

You fly any of FS9's 24 aircraft, or the add-on aircraft you have, over the FS9 world, from the Wright Flyer to
the Boeing 747, a glider and two helicopters, from any airport with a runway. The sky is ray-traced from
the position of the sun, with volumetric clouds, fog and real shadows. Flights
start at Seattle-Tacoma (KSEA) until you choose
another one, and at a gate, on an apron, on a runway or on the approach, as you like.

<img width="200" height="200" alt="OpenFS_icon" src="https://github.com/user-attachments/assets/c50ae54c-0bd8-4660-ae77-04931f6972a8" />


https://github.com/user-attachments/assets/edbd164e-639d-4039-8662-953a16c953fe

<img width="1919" height="990" alt="Captura de pantalla 2026-12-29 174210" src="https://github.com/user-attachments/assets/beea6729-7897-46fc-a9be-d194e2c38a2f" />
<img width="1493" height="840" alt="Captura de pantalla 2026-12-29 144437" src="https://github.com/user-attachments/assets/0ad98829-23d2-42a2-906e-a1532f4b0637" />

## Install

| File | For |
| --- | --- |
| `OpenFS-<version>-setup.exe` | 64-bit Windows 10 and 11. It asks whether OpenFS is only for you or for all users of the computer. |
| `OpenFS-<version>-windows.zip` | The same without an installer: unpack it and start `openfs-launcher.exe`. |
| `openfs_<version>_amd64.deb` | Ubuntu 24.04, Debian 13 and later: `sudo apt install ./openfs_<version>_amd64.deb` |
| `OpenFS-<version>-x86_64.AppImage` | Other Linux systems of the same age. Allow it to run as a program and start it. |
| `OpenFS-<version>-macos.dmg` | macOS 11 and later, Apple and Intel processors. Open it and pull OpenFS onto Applications. |
| `OpenFS-<version>-macos.pkg` | The same as an installer. |
| `OpenFS-<version>-ios.ipa` | iPhone and iPad with iOS 15 and later. See below. |
| `OpenFS-<version>.apk` | Android 8 and later, with Vulkan graphics (nearly every phone since Android 10). Allow the installation from this source when Android asks. |

Every package has one shortcut, for the launcher. The programs are not signed by a
company, so Windows may warn before the first start. macOS refuses the first start: go to
**System Settings > Privacy & Security** and press **Open Anyway**. Removing OpenFS leaves your settings.

**The packages for macOS and iOS were made without a Mac and have never been started on one,
or on an iPhone.** iOS only starts apps that are signed: sign the .ipa with your own Apple ID in a
tool such as AltStore or Sideloadly, or with a developer account.

**On phones** the launcher and the flight are in one app. Satellite imagery needs nothing
else. To fly FS9's or FSX's world and aircraft, copy the simulator's folder to
`Download/OpenFS/FS9` or `Download/OpenFS/FSX` with any file manager or a computer, and
start OpenFS again. The **Directories** page shows where the files of OpenFS are. On iOS that is
the folder **OpenFS** in the Files app, with `FS9` and `FSX` in it.

## Build and run on Windows

You need Rust from <https://rustup.rs> and the Visual Studio Build Tools with
"Desktop development with C++". Then, in this folder:

```powershell
cargo build --release
.\target\release\openfs-launcher.exe
```

The launcher starts `openfs.exe`, so keep both programs in the same folder, with
the `assets` folder next to them. You
can also start the game directly; `cargo run --release -p openfs -- --help`
lists its options.

Run the tests with `cargo test --workspace`. On Linux, `packaging/build.sh` makes the
Windows and Linux packages, `packaging/android.sh` the one for Android,
and `packaging/apple.sh` those for macOS and iOS. The files say what they need.

## First flight

1. Press **Fly Now!** in the launcher. The first time, it needs a while to go through
   FS9's scenery files. It keeps notes, so later starts are quick.
2. Press **F4** for full throttle. Steer with **Left** and **Right**.
3. At about 60 knots in the Cessna, more in heavier aircraft, hold **Down** gently to lift off.
4. Follow the arrow at the top to the next airport. **N** picks another one.
5. To land, slow to about 65 knots in the Cessna with flaps (**F7**), pull the throttle back
   (**Page Down** or **F1**), and brake with **B** once you are down.

| Key | Action |
| --- | --- |
| Up / Down | Nose down / nose up |
| Left / Right | Bank, and steer on the ground |
| Z / X | Rudder left / right |
| F1 / F2 / F3 / F4 | Throttle idle / less / more / full |
| F6 / F7 | Flaps up / down one notch |
| G | Landing gear up / down |
| / | Spoilers: off, armed (they come out at touchdown), out |
| L | Lights: off, navigation, taxi, all |
| Ctrl+Alt+S | Switch the systems on, one after another |
| Ctrl+E | Start the engines; again when parked to stop them |
| Shift+Up / Shift+Down, or Home / End | Trim nose down / nose up |
| . | Wheel brakes, and with Ctrl the parking brake |
| S | Next view |
| F9 / V | 2D cockpit / virtual cockpit |
| D / Shift+D | Drone outside / inside |
| F / C | Free camera / cinematic |
| I J K L, U O | Move the drone or free camera |
| [ / ] | Slower / faster drone or free camera |
| Shift+1 to Shift+9 | Panel windows, such as the radios or the GPS |
| Ctrl+Shift+U | Hide or show the interface |
| Mouse drag, wheel | Look around, zoom |
| Shift+F2 | Full reverse thrust on or off (the Back button of a gamepad) |
| Ctrl+R | Replay |
| Ctrl+1 to Ctrl+6 | Your six camera slots |
| Y | Slew mode, with the keys of FS9 |
| W / Shift+W | Wing view and your own cameras / change them |
| H, Alt+Enter, Esc | Keys, full screen, menu |

These are the defaults, close to those of FS9. **Settings > Controls** changes all of
them, for the keyboard, joystick buttons and joystick axes, and is also in the menu
during a flight. Press **H** to see the keys that are set now.

In a helicopter, **Page Up** and **Page Down** raise and lower it, and the arrow
keys tilt it. The glider starts in the air.

**Slew mode** moves the aircraft without flying it: 8 and 2 forward and back, 4 and 6
sideways, 1 and 3 turn, Q and A up and down, 5 stops, and Ctrl+Space levels it.

**Reverse thrust** works on the ground. It builds up smoothly over 7 seconds to its limit of
95 %, and fades out again. Its sound is at its loudest from 70 %, and the engines get a little quieter meanwhile.

**Replay** (Ctrl+R) shows the last 20 minutes of the flight from any camera, at several speeds. You can go on
flying from any moment of it.

**Window views** look out through a cabin window or from the cockpit with its sounds. The six slots start with
the left and right window, left and right wing, behind the wing and the tail, and each can be changed.

**Your own cameras** (Shift+W) are fixed to the aircraft where you put them, with their
own zoom and shaking. The first one looks along the wing.

## Gamepads

A gamepad is assigned by itself as soon as it is plugged in: Xbox-type gamepads, and those
of PlayStation. Its left stick flies, the right one looks around, the triggers are the
rudder, and the shoulder buttons take away and give power. A brakes, B is the landing
gear, X the spoilers, Y the next view, Start the menu, and Back (Select) shows the keyboard menu,
which has a button for everything that a key can do. While the drone or free camera is steered, the
shoulder buttons change its speed. The cross has the
flaps up and down and the trim left and right. **Settings > Controls** changes any of it,
and **Assign Gamepad Automatically** there brings all of it back.

In the launcher and in menus the left stick or the cross moves a **cursor**: A clicks, B goes back,
and the right stick scrolls. During a flight, press the right stick to get the cursor for the cockpit.
On a Mac only gamepads work, not yokes and joysticks.

## Touchscreens

Touch the screen during a flight, and controls for fingers appear: the throttle and the
rudder, a lever that goes sideways, on the left, and the stick on the right. **Menu > Settings** can swap the sides.
There are buttons for flaps, trim, brakes, lights, and gear and spoilers where there are some. Pull the
throttle below its end to reverse the thrust of jets. A finger anywhere else turns the
view, and two zoom. **Keys** opens the keyboard menu, **Menu** has the size and transparency of all this, and **Hide** takes
everything away. They leave when you press a key. Without a touchscreen they never show.

## Cockpits

Aircraft bring their own panels, virtual cockpits and gauges. Click on switches and knobs
with the mouse, and turn knobs with the wheel. The autopilot, radios, lights, engines, fuel
and electricity behind them are OpenFS's own. Gauges in `.gau` files are 32-bit Windows
programs. OpenFS runs them in an interpreter, so they can reach neither your files nor
your system. Some add-on aircraft have no virtual cockpit; they use their 2D panel.

What was read for an aircraft is kept in one compressed file in `%APPDATA%\OpenFS\aircraft`,
for the last 60 aircraft. You can delete that folder at any time.

## Time and weather

**Weather and Time** in the launcher, or the menu (Esc) during a flight. **Real time** puts the sun, the moon and the stars where they are over that
place now. **Real weather** takes wind, clouds, rain, snow, storms, temperature, pressure
and visibility from the report (METAR) of the airport nearest to you. The reports come from
[aviationweather.gov](https://aviationweather.gov/data/api/) of the US National Weather
Service, which is told about where you are flying. It needs the internet, and without it
the weather stays as it was. **By date** picks the season that fits the day and the place.

## Add-ons

- **Aircraft**: every aircraft in FS9's `Aircraft` folder is found by itself. For
  aircraft kept somewhere else, press **Add aircraft folder...** on the Add-ons
  page. They are used from where they are. Aircraft without a panel are made for airport
  traffic and are only listed under **All, with airport traffic**. The list has parts for OpenFS's own
  aircraft, those of FS2004 and those of FSX.
- **Prepar3D**: freeware aircraft made for Prepar3D v1 to v5 work like other add-ons:
  add the folder that has them. The folders `Documents\Prepar3D v3 Add-ons` to `v5 Add-ons` are
  looked through by themselves. Models of v1 to v3 are files like those of FSX. For the longer ones of
  v4 and v5, OpenFS works out the layout from the file, which has not been tried with real files yet.
  Displays that an add-on draws with its own program (.dll) stay dark.
- **Scenery**: what is switched on in FS9's own Scenery Library is used, and so are the
  folders in `Addon Scenery` that FS9 does not list yet. The **Add-ons** page
  switches those on and off, and adds scenery from other folders.

## Flight Simulator X

Choose the folder of FSX on the **Directories** page, and **FSX** as the scenery type of a
flight. FSX's landscape, airports, buildings, aircraft, virtual cockpits and gauges are then
used. This is new: Seattle, the Cessna 172 and the Boeing 737-800 were looked at closely,
other places and aircraft less or not at all. Moving maps and the GPS stay empty.

## Older simulators

The folder of Flight Simulator 98, 2000 or 2002 can be added on the **Directories** page, for its scenery and
aircraft. This is **experimental**: it was written from what is known of the files and has not been tried with
the real ones.

## Offline world

**OpenFS World** needs neither the internet nor another simulator. It has the whole
Earth in 300 MB: satellite pictures with about 600 m to a dot, 40 m around airports with runways of 2,400 m and more,
real heights and kinds of land that decide what grows where, and at airports the real taxiways, aprons and
buildings.

## Satellite imagery

Choose **Satellite** as the scenery type of a flight. The ground is then made of
real pictures and heights that arrive while you fly, with 30,799 airports. This needs the
internet but not FS9. Pictures and maps are only kept in memory, never on the disk.

Buildings, terminals, taxiways, aprons and trees stand where they really are. Their outlines and heights
come from open maps, which OpenFS takes in their newest monthly edition. A height that nobody
has entered is guessed from the size and use of the building. Walls are pictures made by OpenFS, and roofs have the
colour that they have from above. Trees also grow where the pictures show woods. **Autogen density** sets how many there are
and how far away they are drawn.

| What | From | Terms |
| --- | --- | --- |
| Aerial pictures of the United States, about 2 m | USGS The National Map | Public domain |
| Pictures of the rest of the world, about 10 m | [EOxCloudless](https://cloudless.eox.at) by EOX IT Services GmbH (contains modified Copernicus Sentinel data 2024) | CC BY-NC-SA 4.0: **not for commercial use** |
| Heights | Terrain Tiles on AWS (Mapzen, USGS, SRTM and others) | Credit the sources |
| Buildings, taxiways, aprons, trees and water | [Overture Maps Foundation](https://overturemaps.org), with © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright) | ODbL: credit the sources |
| Airports, in `assets/airports.tsv` | [OurAirports](https://ourairports.com/data/), with runways placed after OpenStreetMap | Public domain; ODbL |
| Pictures of the offline world, in `assets/world.openfs` | [ESA WorldCover](https://esa-worldcover.org) 2021, contains modified Copernicus Sentinel data | CC BY 4.0 |

If you have an account at a map service, **Settings > General** takes the address of its
tiles instead, such as `https://example.com/tiles/{z}/{x}/{y}.jpg`.

## Display settings

**Settings > Display** in the launcher has the same kinds of settings as FS9, from
mesh complexity to lens flare, and six ready-made qualities from ultra potato, for
devices with 2 GB of memory, to ultra high. OpenFS picks one that fits before the first start: ultra potato
with little memory, low on phones and medium on computers. On phones every quality draws less. **Scenery complexity** is for the buildings that FS9 places at airports
and in cities, and **Autogen density** for the houses and trees around them. If the game is slow, start with a lower global quality. The clouds
cost the most. During a flight, press **Esc** and choose **Display settings** to
see changes at once.

**Save power** holds the frame rate and the resolution down so that a phone or laptop stays cooler and
its battery lasts longer. It comes on by itself on battery.

On the **Hardware** tab, **Full-screen resolution** sets the size of the screen while
OpenFS fills it. **Hold the frame rate** lowers the 3D resolution while the
graphics card cannot keep up, and raises it again when it can. **Show the frame
rate** puts both numbers at the top of the window.

## Source layout

- `crates/launcher`: the launcher window, saved settings, starting the game
- `crates/phone`: both in one window, for Android and iOS
- `packaging`: installers and packages
- `third_party`: a changed library that Android needs for gamepads
- `crates/game`: the simulator
  - `flight.rs`: flight model and wheels, and staying above the ground
  - `spec.rs`: what makes each type of aircraft fly differently
  - `audio.rs`: engine, wind and other sounds
  - `world.rs`: landscape height, forests and airfields
  - `terrain.rs`: cuts the landscape into tiles
  - `models.rs`, `mesh.rs`: the aircraft and buildings, made in code
  - `render.rs`, `shaders/world.wgsl`: 3D graphics
  - `atmosphere.rs`, `cloud_noise.rs`, `effects.rs`, `shaders/`: sky, clouds, fog and lens
  - `shadow_map.rs`: shadows of the sun
  - `earth.rs`: places, heights and airports of the FS9 world for the flight
  - `ground.rs`, `airports.rs`, `sky.rs`: draw FS9's ground, airports and sky
  - `objects.rs`: FS9's buildings, houses and trees
  - `earth_view.rs`, `loader.rs`: prepare that in the background while flying
  - `touch.rs`: controls for fingers
  - `cockpit.rs`, `panel_view.rs`: the aircraft's systems, gauges and panel windows
  - `views.rs`, `own_cameras.rs`, `window_view.rs`, `shake.rs`: the cameras
  - `replay.rs`: records flights
  - `town.rs`: buildings, taxiways and trees of the satellite world
  - `lights.rs`, `stand.rs`: lights with their glow; finds gates and aprons
  - `keyboard.rs`: the keyboard menu
  - `slew.rs`, `trails.rs`: slew mode; contrails, spray and smoke
  - `instruments.rs`: OpenFS's own instrument panel
  - `app.rs`: window, keyboard and views
  - `fs9.rs`: shows an aircraft read from FS9 files
- `crates/gauges`: panels, XML gauges, `.gau` gauges, and the systems they read
- `crates/stream`: fetches satellite pictures and heights and keeps them in memory, and reads the offline world
- `assets`: the list of airports and OpenFS's own runway textures; `tools` has the scripts that made them
- `crates/settings`: display settings, control assignments, joysticks and screen sizes, shared by both programs
- `crates/formats`: what OpenFS reads from an FS9 installation
  - `aircraft.rs`, `cfg.rs`: aircraft folders and settings files
  - `sound.rs`, `wav.rs`: which sounds an aircraft makes, and the recordings
  - `mdl.rs`, `mdlx.rs`: 3D models with moving parts, of FS9 and FSX
  - `fsx.rs`, `ptc.rs`: terrain of FSX
  - `bmp.rs`: textures, including DXT-compressed ones
  - `pack.rs`: the compressed file of an aircraft
  - `scenery.rs`: all scenery areas together, as `scenery.cfg` layers them
  - `raster.rs`, `vector.rs`, `grid.rs`: heights, land types, coasts and roads
  - `objects.rs`, `autogen.rs`: what stands on the ground, and where
  - `airport.rs`: runways, taxiways, aprons and airport names

Settings, notes about the scenery files and the log of the last flight are in `%APPDATA%\OpenFS`.

## Not there yet

- Weight, engines, wings, flaps and wheels come from `aircraft.cfg`, but the flight
  model is that of OpenFS. The `.air` file is not read.
- VOR, ILS and NDB stations, and the map pages of the GPS. The radios tune, but receive nothing.
- Add-ons that change FS9 itself while it runs, or that need FSUIPC or other modules.
- Lit windows at night, and taxiway signs.
- A few kinds of objects in scenery made for older versions of Flight Simulator, such as edge lights. Most of it shows.
- Buildings of the satellite world that are more than 9 km away.
- Some houses and trees of FSX, and the maps and a few values of its gauges.

## Licences

Facts about FSX's files come from [flightsimlib](https://github.com/seanisom/flightsimlib) by Sean Isom (MIT, see
`licenses/flightsimlib.txt`). `third_party/README.md` has what OpenFS changed in the
library `android-activity`. `licenses/world.txt` has the sources of the offline world.

## Coming later

OpenFS's own Boeing 737-800 and Airbus A321-200; OpenFS Ultralight for devices with 512 MB of memory, and
OpenFS Lite for those with 4 GB, both 32 and 64 bits.
