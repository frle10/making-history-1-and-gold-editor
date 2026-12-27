# tools/ — what each file does

Everything runs from the root of the repository, e.g. `python tools/convert_scenario.py`. The docstring at the top of each
file has its usage and details. When you add a file here, add it to this list.

**Type**: *app* = started by the user · *command* = run from a terminal · *module* = imported by other files.
Several commands are imported by the editor too, and a few modules run a small test or report when started on their own.

## Editor
| File | Type | What |
|---|---|---|
| `editor_server.py` | app | HTTP server with every `/api/...` route; serves the pages of `editor/` |
| `mheditor_app.py` | app | MHEditor as a desktop program (WebView2 window); this is what `MHEditor.exe` runs |
| `editor_ventana.py` | app | Opens the editors in an installed browser, without its bars |
| `mh_mcp.py` | app | MCP server: lets an AI client use the editor's tools |
| `ai_chat.py` | module | AI chat of the editor pages: providers, local keys, routes the AI can use |
| `gamepaths.py` | module | Where each game is installed; switches the other modules between MH1 and Gold |
| `progress.py` | module | Progress of the current action, for the loading bar |
| `diag_log.py` | module | Diagnostic log (`MHEditor.log`) |
| `scenario_i18n.py` | module | Server messages in the editor's language |
| `editor/` | — | HTML pages, their JavaScript and the translations (`i18n.js`, `i18n_en.json`, `i18n_ru.json`) |
| `data/` | — | Data files read by the tools (`nif.xml`, region equivalences, parties) |

## Maps and regionpacks
| File | Type | What |
|---|---|---|
| `mhmap.py` | module | Reader and writer of `regions.bin`, `borders.brd` and `regions.nts` |
| `editor_core.py` | module | Region editor project: regions, topology, save, install, history |
| `outlines.py` | module | Exact region outlines from their mesh |
| `transfer.py` | module | Moves pieces of map between regions |
| `new_region.py` | module | New regions in the map binaries |
| `new_pack.py` | module | Regionpack from scratch (fictional world) |
| `port_regionpack.py` | command | Copies a regionpack between MH1 and Gold |
| `changelog_keys.py` | module | Keys of `changelog.json`, in English and Spanish |
| `vanilla_ref.py` | module | Unmodified copy of World, used as reference |
| `geojson_io.py` | module | Exports and imports a scenario as GeoJSON |
| `geojson_compare.py` | module | Compares outlines about to be imported with the map |
| `geo_sources.py` | module | Outlines from OpenStreetMap and KML / KMZ |
| `export_map.py` | command | Exports the map to GeoJSON and PNG |
| `fix_region_types.py` | command | Repairs a regionpack whose land regions became sea |
| `move_border.py` | command | Moves the land on one side of a KML line to another region |
| `fit_country.py` | command | Fits a country's land borders to a GeoJSON polygon |
| `straighten_meridian.py` | command | Straightens a border that follows a meridian |
| `strait_limit.py` | command | One-off: eastern limit of the Strait of Magellan |
| `parse_regions.py`, `parse_borders.py` | command | First parsers of the formats; `mhmap.py` replaces them |

## Terrain textures
| File | Type | What |
|---|---|---|
| `terrain_image.py` | module | Exports and imports the terrain background as an image |
| `terrain_colors.py` | module | Colours per terrain type for map exports |
| `game_palette.py` | module | Terrain palette of each game |
| `background_restore.py` | module | Restores the background where no border is drawn |
| `fix_texture.py` | command | Repaints the borders on the textures after moving one |
| `paint_changes.py` | command | Applies the changes of `fit_country.py` to the textures |
| `port_tiles.py` | command | Carries texture changes from one game to the other |
| `preview_tiles.py` | command | Before / after preview of an area |

## Scenarios
| File | Type | What |
|---|---|---|
| `scenario_core.py` | module | Scenario store: XML documents, tabs, options, validation, save |
| `scenario_layers.py` | module | Map layers, bulk actions, validators, creation of cities and armies |
| `scenario_events.py` | module | Events, decisions and AI rules in plain words; templates |
| `scenario_create.py` | module | New objects: nations, fleets, alliances, wars… |
| `scenario_new.py` | command | Scenario from scratch on a new regionpack |
| `scenario_tools.py` | module | Scenario-wide tools: mass remove, infrastructure, AI rules |
| `scenario_extra.py` | module | Extras missing compared with `ed.exe` |
| `scenario_compare.py` | module | Differences between two scenarios and transfer of items |
| `region_transfer.py` | module | Exports and imports regions between scenarios |
| `convert_scenario.py` | command | Converts a scenario between MH1 and Gold |
| `xmlmerge.py` | module | Three-way merge of game XML |
| `xml_tolerant.py` | module | Reads the malformed XML the game accepts |
| `event_lint.py` | command | Strict checker of events and AI parameters |
| `savegame.py` | module | Reads saved games (`.mlc`) and turns them into a scenario |
| `bulk_units.py` | module | Creates units for many countries at once |
| `tech_units.py` | module | Marks as completed the research that a country's units need |
| `research_defaults.py` | module | What a country can build from the start |
| `icon_defaults.py` | command | Units and research without a valid image, and their fix |
| `anthems.py` | module | National anthems |
| `wikidata.py` | module | Looks up cities and countries in Wikidata |
| `file_identify.py` | module | Identifies any game file and says how to open it |

## Images and 3D models
| File | Type | What |
|---|---|---|
| `image_tools.py` | module | TGA files, scenario title and buttons, flags |
| `image_assets.py` | module | Game images that can be edited from the scenario editor |
| `nif.py` | module | NIF reader and writer, driven by `data/nif.xml` |
| `nif_mesh.py` | module | Meshes, textures and bones of a NIF; glTF / OBJ export and import |
| `models3d.py` | module | 3D models of the units and where the game looks for them |
| `models_api.py` | module | API of the model editor page |
| `sprite_scale.py` | module | Scale of the 3D models |
| `nst_model.py` | command | Reader of The Great War / The Second World War models (`.nst`) |
| `fbx_read.py` | module | Minimal binary FBX reader |

## Imports from other games
| Files | From |
|---|---|
| `mh2_import.py` | Scenarios of Making History II, The Great War and The Second World War |
| `mh2_regions.py`, `mh2_geojson.py`, `mh2_world_geojson.py` | Making History II map to GeoJSON (format: `MH2_NST_FORMATO.md`) |
| `mh2_plan.py`, `mh2_build_pack.py`, `mh2_install.py` | WorldMH2 regionpack: plan, build, install |
| `mh2_make_world2.py`, `mh2_world2_completo.py` | MH2World2 regionpack |
| `tgw_region_map.py`, `tgw_make_pack.py` | The Great War / The Second World War map: region equivalences, WorldTGW regionpack |
| `tgw_units.py`, `tgw_new_units.py` | Unit models of those two games: replacing existing units, or as new unit types |
| `sww_port.py` | The other way round: WorldHOI4 to The Second World War |
| `hoi4_geojson.py`, `hoi4_make_pack.py`, `hoi4_import.py` | Hearts of Iron IV: map, regionpack, scenario |
| `eu4_geojson.py`, `eu4_make_pack.py`, `eu4_import.py` | Europa Universalis IV: map, regionpack, scenario |
| `pax_import.py` | Pax Historia presets |

## The running game
| File | Type | What |
|---|---|---|
| `mh_console.py` | module | Drives the game's headless core (`bin/console.exe`) |
| `game_cli.py` | command | Runs game commands inside a running game |
| `game_log.py` | app | Captures the game's debug messages while playing |
| `game_log_report.py` | command | Reads a game log and says why the game was not created |
| `ai_player.py` | app | AI player for multiplayer games |
| `sp_chat.py` | app | Diplomatic chat with the CPU nations in single player |
| `sp_chat_mod.py` | command | Interface mod that `sp_chat.py` needs |
| `idioma_juego.py` | command | Changes the language of the game |
| `licencia_juego.py` | command | Fixes the «Invalid License Key» error |
| `dead_keys.py` | command | Lets the running game take accented letters |
| `fuente_jp.py`, `jp_wrap.py` | command | Japanese fonts and line breaks |
| `pe_info.py` | command | Exports, imports and strings of the game's executables |

## Mods and one-off scenarios
| File | What |
|---|---|
| `political_parties.py` | Political parties |
| `mod_sell_units.py` | «Sell» button for military units |
| `popup_filter_mod.py` | Fewer pop-up windows |
| `build_totr.py` | Builds the scenario «Triumph of the Reich REMADE» |
| `uganda_tlop.py`, `uganda_secret.py`, `anim_knuckles.py`, `fbx_knuckles.py` | Playable Uganda and its unit |

## Checks
| File | Needs | What |
|---|---|---|
| `check_mh_mcp.py` | the game, for most of it | MCP server, on scratch copies |
| `check_new_region_population.py` | nothing | Population arithmetic of new regions |
| `check_save_robust.py` | an editor project | Saving the map when something fails |
| `check_map.py` | two maps | Integrity of a modified map against the original |
| `roundtrip.py` | a map | Reads and writes a map and compares the bytes |
| `check_models_e2e.py` | the game | 3D model editor, through its HTTP API |
| `event_ingame_test.py` | the game | Plays turns without a window and reports freezes |

## Building and publishing
| File | What |
|---|---|
| `build_exe.py` | Builds `MHEditor.exe` |
| `exportar_github.py` | Makes the folder of the public repository |
| `i18n_extract.py` | Lists the texts missing from the translations |
