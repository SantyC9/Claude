# roblox-vfx local settings

- ROBLOX_VFX_LIB: C:\Users\User\Documents\Codex\RobloxSkillsWork\vfx_lib
- Studio bridge: Official Roblox Studio MCP (`StudioMCP.exe` via `C:\Users\User\Downloads\GPT\CHAT GPT\Fish a Brainrot\map_build\studio_mcp_client.py`, pass `datamodel_type="Edit"` / `"Client"` / `"Server"`). Also note local installed plugin `C:\Users\User\AppData\Local\Roblox\Plugins\VFX Forge.rbxmx` (`1.24 MB`, EmitModule) and in-place `ReplicatedStorage.CharacterVFXTemplates`.
- Sink port: 48752
- Blender: C:\Program Files\Blender Foundation\Blender 5.3\blender.exe
- Lune folder: not installed on PATH (skip optional Lune check or verify in Studio directly)
- VFX research folder: C:\Users\User\Documents\Codex\RobloxSkillsWork\vfx_research
- Open Cloud key: ROBLOX_OPEN_CLOUD_API_KEY (env var or HKCU\Environment; USER_ID = 9280503859 — never write the key value into any file)
- Optional Python extras: Blender 5.3 Python (`C:\Program Files\Blender Foundation\Blender 5.3\5.3\python\bin\python.exe`) has `numpy` and `zstandard`. System Python has stdlib; `ffmpeg` is on PATH.
- Texture library and meshes: run first-run build commands as needed (save into `ROBLOX_VFX_LIB`).
