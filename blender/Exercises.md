# Exercise models

Open Exercises.blend in Blender 4.3 or later. The five clothed figures are spaced along X. Select one and use Numpad . to frame it. Use Material Color in Solid view. The timeline previews the three poses and return. For teaching, the website and the 1280 × 720 two-view videos use exercise-specific durations in seconds.

| Model | Setup | Move | Hold | Return |
| --- | ---: | ---: | ---: | ---: |
| Seated plantar fascia stretch | 4 | 3 | 10 | 3 |
| Straight knee calf stretch | 4 | 3 | 30 | 3 |
| Bent knee soleus stretch | 4 | 3 | 30 | 3 |
| Seated heel raises | 4 | 2 | 1 | 3 |
| Standing heel raises with towel | 4 | 3 | 2 | 3 |

The models are educational approximations with interpolated poses. Hand contact and joint motion are approximate. No motion capture or clinical validation was performed. Refer to the written instructions and the linked instructor demonstrations for technique.

## Rebuild

Place [MakeHuman hm08 base.obj](https://github.com/makehumancommunity/makehuman/blob/master/makehuman/data/3dobjs/base.obj) beside trainer.py and mh.py. The head and foot geometry uses portions of this CC0 mesh by Data Collection AB, Joel Palmius and Jonas Hauquier. The remaining geometry and animation are procedural. From this folder run `blender -b -P trainer.py` to rebuild Exercises.blend and move0.bin through move4.bin. Each binary holds two little-endian uint32 counts (vertices, triangles), uint16 triangle indices, RGB bytes and three sets of signed int16 XYZ coordinates in 1/150 cm units. The interactive software renderer is embedded in index.html.

[Exercise reference from Sherwood Forest Hospitals NHS](https://www.sfh-tr.nhs.uk/patients-and-visiting/patient-information-leaflets/musculoskeletal-msk/heel-pain-plantar-fasciitis)
