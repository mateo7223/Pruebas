import json,subprocess,sys,time,os,shutil
from pathlib import Path

PY=sys.executable
NPM=shutil.which('npm.cmd' if os.name=='nt' else 'npm')
ETAPAS=[
 ('ESLint',[shutil.which('npx.cmd' if os.name=='nt' else 'npx'),'eslint','--max-warnings','0','--no-config-lookup','--rule','complexity: [warn, 5]',*map(str,Path('.').glob('p1*.js'))],None),
 ('Jasmine y c8',[NPM,'run','cobertura'],'coverage/coverage-summary.json'),
 ('Stryker',[NPM,'run','mutacion'],'reports/mutation/mutation.json'),
 ('Combinatoria',[PY,'p2s1_combinatoria.py'],'combinatoria.json'),
 ('Casos CSV',['node','csv.js'],None),
 ('Comparación',[PY,'p3s1_comparacion.py'],'comparacion.json'),
 ('Confiabilidad',[PY,'p3s2_modelo_confiabilidad.py'],'modelo.json'),
 ('Métricas',['node','p1s3_metricas.js'],'metricas.json')]

def ejecutar():
    resultados=[]
    for i,(nombre,cmd,archivo) in enumerate(ETAPAS,1):
        inicio=time.perf_counter()
        if archivo: Path(archivo).unlink(missing_ok=True)
        try:
            r=subprocess.run(cmd,capture_output=True,encoding='utf8',errors='replace',timeout=360)
            log=r.stdout+r.stderr
            if i==1 and not log and r.returncode==0: log='ESLint · 0 errores y 0 advertencias. Umbral de complejidad 5.'
            ok=r.returncode==0 and (not archivo or Path(archivo).is_file())
        except Exception as exc:
            ok,log=False,str(exc)
        Path(f'evidencias/{i}.txt').write_text(log,encoding='utf8')
        segundos=round(time.perf_counter()-inicio,3)
        resultados.append(dict(etapa=nombre,estado='OK' if ok else 'ERROR',segundos=segundos))
        print(nombre,resultados[-1]['estado'],segundos,flush=True)
        if not ok: print(log[-600:])
    return resultados

def dashboard(resultados):
    datos={'etapas':resultados}
    for _,_,ruta in ETAPAS:
        if ruta and Path(ruta).exists():
            valor=json.loads(Path(ruta).read_text(encoding='utf8'))
            if '/' in ruta:
                if ruta.startswith('coverage'): datos['total']=valor['total']
                shutil.copyfile(ruta,'evidencias/'+Path(ruta).name)
                continue
            valor.pop('historial',None) if isinstance(valor,dict) else None
            datos[Path(ruta).stem]=valor
    plantilla=Path('panel.html').read_text(encoding='utf8')
    Path('dashboard.html').write_text(plantilla.replace('/*DATOS*/',json.dumps(datos).replace('</','<\\/')),encoding='utf8')
if __name__=='__main__':
    Path('evidencias').mkdir(exist_ok=True)
    resultados=ejecutar()
    Path('evidencias/etapas.json').write_text(json.dumps(resultados,indent=2))
    dashboard(resultados)
    sys.exit(int(any(x['estado']!='OK' for x in resultados)))
