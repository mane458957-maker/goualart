# Assemble les prospects ESPAGNE du 08/12/2026 depuis les fichiers des agents de recherche
import json, os
S='/tmp/claude-0/-home-claude-goualart/fd534f18-b5ed-5fb6-9b06-351b9337b84d/scratchpad/'
ALL=[]
for f in ['p_andalucia.json','p_levante.json','p_cataluna_madrid.json']:
    ALL+=json.load(open(S+f))
PF={
 'your-pool-piscinas':"Por cierto, en su web actual la lista de zonas dice «Municipos» en lugar de «Municipios», y las imágenes llevan como texto alternativo el nombre del archivo, algo que Google tiene en cuenta.",
 'aquaforma-piscinas':"Por cierto, en su web actual el número 856 640 066 que aparece en pantalla llama en realidad al 652 565 942, y el formulario pregunta «¿Qué dese realizar?».",
 'indalacci-piscinas':"Por cierto, en su web actual siguen indexadas en Google páginas de demostración de la plantilla (por ejemplo «portfolio/with-text-condensed»), y no hay enlaces a sus redes sociales.",
}
keep=[]
for x in ALL:
    if x.get('verdict') in ('OK','PAGE'):
        if x['slug'] in PF: x['meta_suivi']['point_faible']=PF[x['slug']]
        if x.get('logo') and not x['logo'].get('url'): x.pop('logo')
        assert not os.path.exists('/home/claude/goualart/piscine/'+x['slug']), x['slug']
        keep.append(x)
json.dump(keep,open('/home/claude/goualart/piscine/_outils/prospects_2026_12_08_es.json','w'),ensure_ascii=False,indent=1)
json.dump([x for x in ALL if x.get('verdict') not in ('OK','PAGE')],open(S+'others.json','w'),ensure_ascii=False,indent=1)
print(len(keep),[x['slug'] for x in keep])
