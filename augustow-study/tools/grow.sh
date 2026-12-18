set -e
cd "$(dirname "$0")/.."
python3 -I -c "
import json
a=json.load(open('area.json')); a.pop('terrain_file',None); a['building_overrides']={}
json.dump(a,open('area.json','w'),ensure_ascii=False,indent=1)"
cd ../Tyaicoon && ./city build ../augustow-study/area.json 2>&1 | tail -2
cd ../augustow-study && ../Tyaicoon/.venv/bin/python -I tools/gugik_heights.py . ../Tyaicoon/generated/augustow-rynek/scene.json
python3 -I -c "
import json
a=json.load(open('area.json')); a['terrain_file']='terrain.json'; a['building_overrides']=json.load(open('gugik/overrides.json'))
json.dump(a,open('area.json','w'),ensure_ascii=False,indent=1)"
../Tyaicoon/.venv/bin/python -I tools/slender.py . ../Tyaicoon/generated/augustow-rynek/scene.json
../Tyaicoon/.venv/bin/python -I tools/typology.py . ../Tyaicoon/generated/augustow-rynek/scene.json
../Tyaicoon/.venv/bin/python -I tools/roof_colors.py . ../Tyaicoon/generated/augustow-rynek/scene.json
cd ../Tyaicoon && ./city build ../augustow-study/area.json --tiles 2>&1 | tail -3
date +%H:%M:%S
