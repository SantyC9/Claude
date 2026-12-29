# Optional source tools
The GLBs and render PNG/JPG files are ready to inspect; no script execution is needed for study. Source code is included for editing or reproducibility. Use an isolated environment, inspect the scripts and install dependencies only with your normal permissions.

Python 3 with numpy, trimesh and Pillow builds the new examples; the optional offline renderer also uses VTK. Example commands from the skill folder:
```
python examples/03_Canopy_Tree/build.py
python examples/04_Waterwheel/build.py
python examples/05_Optimization/build_wall_example.py
python tools/merge_static_materials.py examples/01_Woodland_Waygate/Woodland_Waygate.glb examples/05_Optimization/Waygate_Static_Merged.glb
python tools/render_glb.py examples/03_Canopy_Tree/Canopy_Tree.glb
```
The renderer expects the corresponding original texture tiles beside the asset. It is a preview implementation, not a substitute for checking materials in Blender or Studio. The old gate generators/renderers remain in their corresponding example folders.
